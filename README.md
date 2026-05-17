# Zelda-Style Adventure Game

A 2D top-down action game inspired by the original NES *Legend of Zelda*, built from scratch in Python using [pygame](https://www.pygame.org/).

![Zelda game gameplay demo](demo.gif)

## About

I built this game as my first project in pygame, while learning Python game development. The whole game lives in a single file so the logic is easy to follow end to end. It implements the core building blocks of a 2D action game: a game loop, a tile-based world, collision detection, keyboard input, sword combat, a wandering enemy, a health system, and a game-over screen.

## Features

- Tile-based world rendered from a 2D grid (grass, walls, sand)
- Smooth 4-direction movement with diagonal wall sliding
- Sword combat with attacks oriented to the player's facing direction
- Wandering enemy with simple random-direction AI
- Player health system displayed as hearts in the corner
- Invincibility frames after taking damage (with a visual flash)
- Game over screen with a dimmed overlay

## Installation

You'll need Python 3.8 or newer.

```bash
# Clone the repo
git clone https://github.com/TRAVERSIE/zelda-pygame.git
cd zelda-pygame

# Install pygame
pip install pygame

# Run the game
python zelda_game.py
```

## Controls

| Key | Action |
|-----|--------|
| `W` `A` `S` `D` or Arrow keys | Move |
| `Spacebar` | Swing sword |
| Close window | Quit |

## How it works

The game runs at 60 frames per second. Each frame, the main loop does three things:

1. **Process input** — checks the event queue for key presses and window-close events.
2. **Update state** — moves the player, runs the enemy AI, ticks down timers, checks for collisions.
3. **Render** — draws the tile map, characters, sword, hearts UI, and any overlays.

The world is stored as a 2D list of integers where `0` is grass, `1` is a wall, and `2` is sand. Drawing the world is just a nested loop that paints a colored square for each tile based on its value.

Collision detection treats the player as a rectangle and checks all four corners against the tile grid before allowing movement. Splitting the horizontal and vertical movement checks creates the "wall sliding" effect — pressing into a wall diagonally still lets the player move along it.

The sword attack and player invincibility both use a countdown-timer pattern: a number is set when an event happens, ticks down each frame, and triggers behavior while it's greater than zero.

## Planned improvements

- Replace colored rectangles with pixel-art sprites
- Walking animation (sprite frames per direction)
- Sound effects for sword swings, enemy hits, and damage
- Multiple rooms / screens that connect when you walk off an edge
- Additional enemy types
- Pickups: hearts, rupees, keys
- A boss fight

## Built with

- [Python 3](https://www.python.org/)
- [pygame](https://www.pygame.org/)

## Author

TRAVERSIE — built while learning Python game development.

- GitHub: [@TRAVERSIE](https://github.com/TRAVERSIE)
- Email: s_traversie@hotmail.com
