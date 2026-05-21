# Zelda-Style Adventure Game

A 2D top-down action game inspired by the original NES *Legend of Zelda*, built from scratch in Python using [pygame](https://www.pygame.org/).

![Zelda game gameplay demo](demo.gif)

## About

I built this game as my first complete Python project — a way to practice core programming concepts in a domain I actually enjoy. The whole game lives in a single file so the logic is easy to follow end to end. It implements the building blocks of a 2D action game: a game loop, a tile-based world, collision detection, keyboard input, sword combat, a wandering enemy, a health system, and a game-over screen.

## Features

- Tile-based world rendered from a 2D grid (grass, walls, sand)
- Smooth 4-direction movement with diagonal wall sliding
- Sword combat with attacks oriented to the player's facing direction
- Wandering enemy with simple random-direction AI
- Player health system displayed as hearts in the corner
- Invincibility frames after taking damage (with a visual flash)
- Game over screen with a dimmed overlay

## What I learned

Building this project gave me hands-on practice with concepts that transfer directly to backend, automation, and systems work:

- **Object-oriented design** — modeling entities (player, enemy, sword) as classes with their own state and behavior
- **Event-driven programming** — processing input events from a queue and updating state in response
- **Game loop architecture** — separating input, update, and render phases at a fixed framerate
- **Collision detection algorithms** — rectangular bounds checking, separated horizontal/vertical movement for wall sliding
- **State management** — countdown timers, mode transitions (playing, game over), and frame-based animations
- **Working with 2D data structures** — using nested lists to represent a world grid and translating grid coordinates to pixel positions
- **Reading library documentation** — learning pygame's API from official docs and examples

## Installation

You'll need Python 3.8 or newer.
```bash

# Clone the repo
got clone https://github.com/TRAVERSIE/zelda-pygame.git
cd zelda-pygame

# Install pygame
pip install pygame

# Run the game
python zelda-pygame.py
```
​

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

- Refactor into separate modules (entities, world, scenes) — the single-file approach was a deliberate choice for learning, but a multi-file structure would be more maintainable as the project grows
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

Built by [@TRAVERSIE](https://github.com/TRAVERSIE) while learning Python game development.
