# Flappy Bird (Pygame)

A simple Flappy Bird–style game built with **Python** and **Pygame**. The game features increasing difficulty as your score grows, with faster pipes and smaller gaps to keep things challenging.

## Features

- Classic Flappy Bird gameplay
- Start screen and Game Over screen with buttons
- Score tracking
- Dynamic difficulty system:

  - Pipe speed increases as score increases
  - Pipe gap decreases over time (with safe limits)
- Clean and minimal UI


## How Difficulty Works

As your score increases:

* **Pipe Speed** increases gradually (up to a maximum limit)
* **Pipe Gap** decreases gradually (down to a minimum limit)

This makes the game progressively more challenging the longer you survive.


##  Controls

| Action     | Key                         |
| ---------- | --------------------------- |
| Jump       | Spacebar                    |
| Start Game | Mouse Click on "Start Game" |
| Restart    | Mouse Click on "Restart"    |


## Requirements

* Python 3.8+
* pygame

Install pygame using:

```bash
pip install pygame
```

##  How to Run

1. Clone this repository or download the source file
2. Navigate to the project directory
3. Run:

```bash
python flappy_bird.py
```

## Future Improvements

* Add sound effects and background music
* Add sprite graphics instead of simple shapes
* Add a high-score system
* Difficulty selection modes (Easy / Normal / Hard)

