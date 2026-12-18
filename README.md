# Snake Game

A small Nokia-style Snake game made with Python and Pygame. Move around the grid, eat food to grow, and avoid the walls and your own body. The snake speeds up as your score increases.

## Requirements

- Python 3
- Pygame

## Install

Open a terminal in this project folder and install Pygame:

```bash
python -m pip install pygame
```

If your system uses `python3` to run Python, use `python3` in place of `python` in the commands above and below.

## Run

From the project folder, run:

```bash
python "2D game.py"
```

## Controls

- **Arrow keys** or **WASD**: move the snake
- **Space** or **Enter**: start a new game after game over
- **Close the game window**: quit

The snake cannot turn directly back into itself. The game ends if it hits a wall or its body. Eating food adds one point and makes the snake move faster.

## Code structure

Everything is in [`2D game.py`](2D%20game.py):

- **Setup and constants** initialize Pygame and define the board, colors, directions, fonts, and window.
- **`new_food(snake)`** picks an empty board cell for food.
- **`reset()`** creates the starting snake and initial game state.
- **Main loop** handles keyboard and window events, moves the snake on a timer, and checks for collisions and food.
- **Drawing section** renders the board, score, snake, food, and game-over message.

