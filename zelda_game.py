# My Zelda-style Game - Step 4: Build the World with Tiles
# ------------------------------------------------
# The screen is now a 15x13 grid of 32-pixel tiles. We describe
# the whole map as a list of lists of numbers, and a loop draws
# the right colored square for each number.

import pygame

import random

# --- Setup ---
pygame.init()

# The screen is exactly 15 tiles wide and 13 tiles tall.
TILE_SIZE = 32
MAP_COLS  = 15
MAP_ROWS  = 13
SCREEN_WIDTH  = TILE_SIZE * MAP_COLS   # 480
SCREEN_HEIGHT = TILE_SIZE * MAP_ROWS   # 416
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("My Zelda Game")
clock = pygame.time.Clock()

font_big = pygame.font.SysFont(None, 72)    # None = default font
font_small = pygame.font.SysFont(None, 28)
game_over = False

# --- Colors ---
GRASS_GREEN = (34, 139, 34)     # Tile type 0
WALL_BROWN  = (90, 50, 20)      # Tile type 1 (trees / rocks)
SAND_TAN    = (210, 180, 120)   # Tile type 2 (path / sand)
LINK_GREEN  = (60, 200, 60)     # Our hero
SWORD_SILVER = (240, 240, 240)  # The blade
ENEMY_RED = (200, 40, 40)

# --- The World Map ---
# Each row is one row of tiles. Each number is one tile.
# 0 = grass, 1 = wall, 2 = path
world_map = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1],
    [1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 2, 0, 2, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1],
    [1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]

# --- Player ---
# Start Link at column 2, row 2 (a grass tile).
player_x = 240
player_y = 200
player_width  = 32   # 32 — exactly one tile big
player_height = 32

#Start facing down, like the NES zelda.
facing = "down"

player_hp = 3               # Three hearts
MAX_HP = 3                  # Max we can ever have
invincible_timer = 0        # Frames of invincibility left
INVINCIBLE_DURATION = 60    # 1 second of i-frames after a hit

# How many frames left in the current swing. 0 means not attacking.
attack_timer = 0

# How long a swing lasts, in frames.
ATTACK_DURATION = 12

# How fast Link moves, in pixels per frame.
# At 60 frames per second, a speed of 3 means 180 pixels per second.
player_speed = 3

# --- Enemy ---
enemy = {
    "x": 7 * TILE_SIZE,     # Start near the middle of the map
    "y": 6 * TILE_SIZE,
    "width": 28,            # A little smaller than Link
    "height": 28,
    "speed": 1,
    "direction": "down",
    "move_timer": 60,       # Frames until picking a new direction
    "alive": True,
}

# --- Collision Helpers ---
def is_wall_at(pixel_x, pixel_y):
    """Return True if the tile at this pixel position is a wall."""
    col = pixel_x // TILE_SIZE
    row = pixel_y // TILE_SIZE

    # Safety check: outside the map = treat as wall
    if row < 0 or row >= MAP_ROWS or col < 0 or col >= MAP_COLS:
        return True
    return world_map[row][col] == 1
def can_move_to(new_x, new_y):
    """Check all four corners of Link's rectangle. If ANY corner is in a wall, block the move."""
    #Top-left corner
    if is_wall_at(new_x, new_y):
        return False
    #Top-right corner
    if is_wall_at(new_x + player_width - 1, new_y):
        return False
    #Bottom-left corner
    if is_wall_at(new_x, new_y + player_height -1):
        return False
    #Bottom-right corner
    if is_wall_at(new_x + player_width -1, new_y + player_height -1):
        return False
    return True

# --- Drawing Helpers ---
def draw_world():
    """Loop over every tile in the world_map and draw it as a colored square."""
    for row_index, row in enumerate(world_map):
        for col_index, tile in enumerate(row):
            # Pixel position of this tile on screen
            x = col_index * TILE_SIZE
            y = row_index * TILE_SIZE

            # Pick a color based on what kind of tile this is
            if tile == 0:
                color = GRASS_GREEN
            elif tile == 1:
                color = WALL_BROWN
            elif tile == 2:
                color = SAND_TAN
            else:
                color = (0, 0, 0)  # Unknown tile — draw it black so we notice

            pygame.draw.rect(screen, color, (x, y, TILE_SIZE, TILE_SIZE))
def draw_heart(x, y, full):
    """Draw a small heart (x, y). full=True for red, False for empty."""
    if full:
        color = (220, 30, 30)   # Bright red
    else:
        color = (80, 20, 20)    # dark dim red

    # Two circles for the top "bumps"
    pygame.draw.circle(screen, color, (x + 7, y + 7), 7)
    pygame.draw.circle(screen, color, (x + 17, y + 7), 7)

    # Triangle for the pointy bottom
    pygame.draw.polygon(screen, color, [
        (x + 0, y + 8),
        (x + 24, y + 8),
        (x + 12, y + 22),

    ])


# --- The Game Loop ---
# Every game runs in a loop: check input, update things, draw the screen, repeat.
running = True
while running:

    # 1. Look at every event that happened (key presses, mouse clicks, etc.)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # The user clicked the X button
            running = False  # Stop the loop, which will end the game
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if attack_timer == 0:
                    attack_timer = ATTACK_DURATION

    #Tick the attack timer down every frame                
    if attack_timer > 0:
        attack_timer = attack_timer -1
    # Tick the invincibility timer
    if invincible_timer > 0:
        invincible_timer = invincible_timer - 1

    # 2. Update game state
    # Check which keys are being held down right now.
    if not game_over:
        keys = pygame.key.get_pressed()
        #  ... all the existing movement, enemy update, collision code ...

    keys = pygame.key.get_pressed()

    if keys[pygame.K_a]:
        facing = "left"
        if can_move_to(player_x - player_speed, player_y):
            player_x = player_x - player_speed
    if keys[pygame.K_d]:
        facing = "right"
        if can_move_to(player_x + player_speed, player_y):
            player_x = player_x + player_speed
    if keys[pygame.K_w]:
        facing = "up"
        if can_move_to(player_x, player_y - player_speed):
            player_y = player_y - player_speed
    if keys[pygame.K_s]:
        facing = "down"
        if can_move_to(player_x, player_y + player_speed):
            player_y = player_y + player_speed

    # --- Update the enemy ---
    if enemy["alive"]:
        # Count down the timer; when it hits 0, pick a new direction
        enemy["move_timer"] = enemy["move_timer"] - 1 
        if enemy["move_timer"] <= 0:
            enemy["direction"] = random.choice(["up", "down", "left", "right"])
            enemy["move_timer"] = 60    # ~1 second at 60 fps
        # Check if the enemy touched Link ( only if both are alive and Link isn't invincible)
    if enemy["alive"] and invincible_timer == 0:
        player_rect = pygame.Rect(player_x, player_y, player_width, player_height)
        enemy_rect = pygame.Rect(enemy["x"], enemy["y"], enemy["width"], enemy["height"])
        if player_rect.colliderect(enemy_rect):
            player_hp = player_hp - 1 
            invincible_timer = INVINCIBLE_DURATION
            print(f"Ouch! HP left: {player_hp}")

    # Did Link just die?
    if player_hp <= 0:
        game_over = True
    
         

        # Try to in the current direction (walls will block us)
        if enemy["direction"] == "left":
            if can_move_to(enemy["x"] - enemy["speed"], enemy["y"]):
                enemy["x"]  = enemy["x"] - enemy["speed"]
        elif enemy["direction"] == "right":
            if can_move_to(enemy["x"] + enemy["speed"], enemy["y"]):
                enemy["x"] = enemy["x"] + enemy["speed"]
        elif enemy["direction"] == "up":
            if can_move_to(enemy["x"], enemy["y"] - enemy["speed"]):
                enemy["y"] = enemy["y"] - enemy["speed"]
        elif enemy["direction"] == "down":
            if can_move_to(enemy["x"], enemy["y"] + enemy["speed"]):
                enemy["y"] = enemy["y"] + enemy["speed"]

    # 3. Draw everything
    draw_world()  # Draw the map first (grass, walls, paths)

    # Draw Link on top of the world
    if invincible_timer == 0 or invincible_timer % 10 < 5:
        pygame.draw.rect(screen, LINK_GREEN, (player_x, player_y, player_width, player_height))

    # Draw the sword if Link is attacking
    if attack_timer > 0:
        if facing == "right":
            sword_x = player_x + player_width
            sword_y = player_y + 11
            sword_w = 24
            sword_h = 10
        elif facing == "left":
            sword_x = player_x - 24
            sword_y = player_y + 11
            sword_w = 24
            sword_h = 10
        elif facing == "down":
            sword_x = player_x + 11
            sword_y = player_y + player_height
            sword_w = 10
            sword_h = 24
        elif facing == "up":
            sword_x = player_x + 11
            sword_y = player_y - 24
            sword_w = 10
            sword_h = 24
        # Check if the sword's rectangle hit the enemy
        sword_rect = pygame.Rect(sword_x, sword_y, sword_w, sword_h)
        enemy_rect = pygame.Rect(enemy["x"], enemy["y"], enemy["width"], enemy["height"])
        if enemy["alive"] and sword_rect.colliderect(enemy_rect):
            enemy["alive"] = False
        
        # Draw the sword
        pygame.draw.rect(screen, SWORD_SILVER, (sword_x, sword_y, sword_w, sword_h))

    # Draw the enemy if it's alive
    if enemy["alive"]:
        pygame.draw.rect(screen, ENEMY_RED, (enemy["x"], enemy["y"], enemy["width"], enemy["height"]))
    # Draw the hearts UI
    for i in range(MAX_HP):
        heart_x = 8 + i * 30    # 8 pixels from the edge, 30 pixels between hearts
        heart_y = 8
        is_full = i < player_hp
        draw_heart(heart_x, heart_y, is_full)

    # Draw the game over screen on top of everything
    if game_over:
        # Dim the world by drawing a dark semi-transparent rectangle
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(150)      # 0 = invisible, 255 = solid
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        # The big "GAME OVER" text
        text = font_big.render("GAME OVER", True, (255, 60, 60))
        text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20))
        screen.blit(text, text_rect)

        # Smaller hint in text below
        hint = font_small.render("Close the window to quit", True, (240, 240, 240))
        hint_rect = hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 30))
        screen.blit(hint, hint_rect)


    pygame.display.flip()      # Show what we just drew

    # 4. Wait so we don't run faster than 60 frames per second
    clock.tick(60)

# When the loop ends, cleanly shut pygame down
pygame.quit()






