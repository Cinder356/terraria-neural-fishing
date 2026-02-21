import os
import subprocess
import io
from PIL import Image


def get_cursor_position():
    """Получает координаты курсора в Wayland (Hyprland или KDE)."""
    desktop = os.environ.get("XDG_CURRENT_DESKTOP", "").lower()

    try:
        if "hyprland" in desktop:
            out = (
                subprocess.check_output(["hyprctl", "cursorpos"])
                .decode("utf-8")
                .strip()
            )
            x, y = map(int, out.split(","))
            return x, y
        elif "kde" in desktop:
            out = subprocess.check_output(
                ["qdbus", "org.kde.KWin", "/KWin", "org.kde.KWin.cursorPos"]
            ).decode("utf-8")
            lines = out.strip().split("\n")
            x = int(lines[0].split(":")[1].strip())
            y = int(lines[1].split(":")[1].strip())
            return x, y
    except Exception as e:
        print(f"Ошибка при получении координат: {e}")

    raise NotImplementedError(f"Окружение '{desktop}' пока не поддерживается.")


def capture_area(x, y, width, height):
    """
    Делает скриншот области в памяти и возвращает объект PIL.Image.
    Этот объект можно сохранить в файл или преобразовать в numpy array.
    """
    geometry = f"{x},{y} {width}x{height}"

    try:
        # Символ '-' в конце означает, что grim отдаст картинку в stdout, а не в файл
        result = subprocess.run(
            ["grim", "-g", geometry, "-"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=True,
        )

        # Читаем байты из вывода grim и загружаем их в Pillow
        image_bytes = result.stdout
        image = Image.open(io.BytesIO(image_bytes))

        # Конвертируем в RGB (grim отдает RGBA или RGB, лучше стандартизировать)
        return image.convert("RGB")

    except FileNotFoundError:
        print("❌ Ошибка: утилита 'grim' не найдена.")
        return None
    except subprocess.CalledProcessError as e:
        print(f"❌ Сбой grim: {e.stderr.decode('utf-8')}")
        return None


def capture_around_cursor(width, height, x_offset=0, y_offset=0):
    """
    Вычисляет область вокруг курсора и возвращает объект изображения.
    """
    try:
        x, y = get_cursor_position()
    except NotImplementedError as e:
        print(e)
        return None

    # Вычисляем верхний левый угол
    start_x = max(0, int(x - width / 2)) + x_offset
    start_y = max(0, int(y - height / 2)) + y_offset

    # print(
    #     f"📍 Курсор: ({x}, {y}) | Захват области: {start_x},{start_y} {width}x{height}"
    # )

    return capture_area(start_x, start_y, width, height)
