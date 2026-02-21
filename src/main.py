import signal
import time
import itertools
from capture_area import capture_around_cursor
from wayland_automation.mouse_controller import Mouse, BUTTON_LEFT
from mouse_utils import click_with_delay
import numpy as np
import keras
from keras.preprocessing import image
from datetime import datetime

IS_MAKING_DATASET = False

SCREENSHOT_DELAY = 0.1
SCREENSHOT_SIZE = (128, 128)
SCRENSHOT_CENTER_OFFSET = (0, -SCREENSHOT_SIZE[1] // 2)

model: keras.Model = keras.models.load_model("terraria_fisher.keras")  # type: ignore
mouse = Mouse()
is_enabled = False


def toggle_is_enabled(signum, frame):
    global is_enabled
    is_enabled = not is_enabled
    print(f"is_enabled = {is_enabled}")


def run_fisher():
    while True:
        if is_enabled:
            img = capture_around_cursor(*SCREENSHOT_SIZE, *SCRENSHOT_CENTER_OFFSET)
            if img:
                img.save("screenshots/last_screenshot.png")

                img_array = image.img_to_array(img)
                img_batch = np.expand_dims(img_array, axis=0)

                pred_st_time = int(time.time() * 1000)
                prediction = model.predict(img_batch, verbose=0)  # type: ignore
                pred_end_time = int(time.time() * 1000)

                probability_bite = prediction[0][0]
                is_bite = probability_bite > 0.7

                print("-" * 20)
                print(f"Поклёвка: {'ДА' if is_bite else 'нет'}")
                print(f"Вероятность: {probability_bite:.5f}")
                print(f"\nPrediction time: {pred_end_time - pred_st_time}")
                # print("-" * 20)
                if is_bite:
                    click_with_delay(mouse, BUTTON_LEFT, 0.05)
                    time.sleep(1)
                    click_with_delay(mouse, BUTTON_LEFT, delay=0.05)
                    time.sleep(1)
        time.sleep(SCREENSHOT_DELAY)


def make_dataset():
    counter = itertools.count()
    while True:
        if is_enabled:
            img = capture_around_cursor(*SCREENSHOT_SIZE, *SCRENSHOT_CENTER_OFFSET)
            if img:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"screenshots/screenshot_{timestamp}_{next(counter)}.png"
                img.save(filename)
                print(f"✅ Saved as {filename}")
        time.sleep(SCREENSHOT_DELAY)


def main():
    signal.signal(signal.SIGUSR1, toggle_is_enabled)
    print("Ready.")
    if IS_MAKING_DATASET:
        print("Making dataset")
        make_dataset()
    else:
        print("Running fisher")
        run_fisher()


if __name__ == "__main__":
    main()
