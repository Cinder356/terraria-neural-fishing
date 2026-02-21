# Terraria Neural Fishing

An automated fishing assistant for Terraria that uses a neural network to detect bites and automatically click at the right moment. Built for Wayland compositors (Hyprland, KDE).

## Features

- 🎣 **Automatic bite detection** - Uses a trained Keras neural network to identify fishing bites in real-time
- ⚡ **Fast inference** - Prediction time typically under a few milliseconds
- 🖱️ **Auto-click** - Automatically clicks when a bite is detected (>70% probability threshold)
- 📸 **Dataset collection mode** - Capture screenshots around the cursor for training data
- 🐧 **Wayland support** - Works with Hyprland and KDE desktop environments

## Requirements

- Linux with Wayland (Hyprland or KDE supported)
- Python 3.x
- Dependencies:
  - `numpy`
  - `keras`
  - `Pillow`
  - `wayland-automation` (for mouse control)
- System utilities:
  - `grim` (for screen capture)
  - `hyprctl` (Hyprland) or `qdbus` (KDE)

## Project Structure

```
terraria-neural-fishing/
├── src/
│   ├── main.py           # Main entry point with fishing logic
│   ├── capture_area.py   # Screen capture utilities for Wayland
│   └── mouse_utils.py    # Mouse click automation
├── dataset/
│   ├── bite/             # Training images of fishing bites
│   └── no_bite/          # Training images without bites
├── screenshots/          # Captured screenshots
├── terraria_fisher.keras # Trained neural network model
└── pyrightconfig.json    # Pyright type checker configuration
```

## Usage

### Running the Fisher

1. Position your cursor over the Terraria fishing bobber
2. Start the script:
   ```bash
   python src/main.py
   ```
3. Toggle automation on/off by sending `SIGUSR1` signal:
   ```bash
   kill -SIGUSR1 <pid>
   ```

### Dataset Collection Mode

To collect training data, set `IS_MAKING_DATASET = True` in `src/main.py`:

```python
IS_MAKING_DATASET = True
```

Screenshots will be saved to the `screenshots/` directory with timestamps. Organize them into `dataset/bite/` and `dataset/no_bite/` for training.

## Configuration

| Parameter | Description | Default |
|-----------|-------------|---------|
| `SCREENSHOT_SIZE` | Capture dimensions | `(128, 128)` |
| `SCRENSHOT_CENTER_OFFSET` | Offset from cursor position | `(0, -64)` |
| `IS_MAKING_DATASET` | Enable dataset collection mode | `False` |
| Bite threshold | Probability threshold for click | `0.7` |

## How It Works

1. **Screen Capture**: Captures a 128x128 area around the cursor using `grim`
2. **Neural Network**: Processes the image through a Keras model to detect bites
3. **Auto-Click**: When bite probability exceeds 70%, performs a mouse click
4. **Cooldown**: Waits 1 second after clicking before resuming detection

## Notes

- Requires the fishing bobber to be visible in the captured area
- Works best when the cursor is positioned near the bobber
- The neural network model (`terraria_fisher.keras`) must be present in the project root

## License

This project is provided as-is for educational purposes.
