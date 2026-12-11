# Turtle Galaxy

A tilted, four-armed spiral galaxy drawn dot by dot with Python's built-in `turtle` module. No images and no third-party libraries, just random numbers and a bit of trigonometry.

## Features

- Four spiral arms that spread out towards the edges
- Colour gradient from gold through red and purple to blue
- Tilted, flattened disc for a 3D look
- Layered glow at the centre
- Animated drawing, so you can watch the galaxy build up
- Same galaxy on every run, thanks to a fixed random seed

## Requirements

- Python 3.6 or later
- `tkinter` (included with most Python installs)

If `tkinter` is missing:

| System | Fix |
|---|---|
| Windows | Re-run the Python installer, choose Modify, tick "tcl/tk and IDLE" |
| Ubuntu / Debian | `sudo apt install python3-tk` |
| macOS (Homebrew) | `brew install python-tk` |

## Run

```bash
git clone https://github.com/YOUR-USERNAME/turtle-galaxy.git
cd turtle-galaxy
python galaxy.py
```

On some systems the command is `python3`. Close the window to exit.

## How it works

The galaxy is drawn in layers, back to front:

| Layer | Function | Dots |
|---|---|---|
| Background stars | `stars()` | 1000 |
| Faint dust | `dust()` | 700 |
| Spiral arms | `arms(900)` | 3600 |
| Bright core | `core()` | 260 |
| Foreground sparkles | `sparkle()` | 25 |
| Central glow | final loop | 4 |

**Spiral shape.** For each point, `d` runs from 0 (centre) to 1 (edge). The radius is `10 + d * 290` and the angle is `k * π/2 + d * 5.5`, where `k` picks one of the four arms. As the radius grows, the angle turns, which makes a spiral.

**Natural scatter.** Gaussian noise is added to every point, and it increases with distance, so the arms are tight near the core and loose at the rim.

**Tilt.** `place()` squashes the y-axis to 55% and then rotates the point by `TILT` radians.

**Colour.** `glow()` converts HSV to RGB. The hue shifts as `d` increases, giving the gradient.

## Customise

| Change | Where |
|---|---|
| A different galaxy | `random.seed(7)` |
| Tilt angle | `TILT = 0.45` |
| Flatter or rounder disc | `y *= 0.55` in `place()` |
| How tightly the arms wind | `d * 5.5` in `arms()` |
| Colours | `0.13 - d * 0.55` in `arms()` |
| Drawing speed | `screen.tracer(10)` (higher is faster) |
