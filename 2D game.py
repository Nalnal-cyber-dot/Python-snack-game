
"""A small Nokia-style Snake game built with Pygame.

The module sets up the game window, stores the current game state, processes
keyboard input, updates the snake on a timer, and draws each frame.
"""

import random
import pygame

# Initialize Pygame modules before creating fonts, the display, or the clock.
pygame.init()

# Board layout: each grid square is CELL pixels wide and tall.
CELL = 20
COLS, ROWS = 30, 22
# LEFT and TOP are the pixel offsets from the window's top-left corner to the board.
LEFT, TOP = 20, 60
WIDTH, HEIGHT = LEFT * 2 + COLS * CELL, TOP + ROWS * CELL + 20

# Create the display and shared drawing helpers used throughout the game.
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 30)
small_font = pygame.font.Font(None, 24)

# Colors are RGB tuples. The palette imitates the classic green Nokia screen.
BG = (155, 188, 15)
DARK = (15, 56, 15)
GREEN = (48, 98, 48)
# Directions are grid-step changes: (horizontal change, vertical change).
UP, DOWN, LEFT_DIR, RIGHT = (0, -1), (0, 1), (-1, 0), (1, 0)


def new_food(snake):
    """Choose a random unoccupied grid cell, or None if the board is full."""
    # Build all free cells first so food can never appear inside the snake.
    empty = [(x, y) for x in range(COLS) for y in range(ROWS) if (x, y) not in snake]
    return random.choice(empty) if empty else None


def reset():
    """Return a fresh game state: body, directions, food, score, and speed."""
    # The snake starts in the center, facing right, with three segments.
    snake = [(COLS // 2, ROWS // 2), (COLS // 2 - 1, ROWS // 2), (COLS // 2 - 2, ROWS // 2)]
    # Both direction values start together so the first move is consistent.
    return snake, RIGHT, RIGHT, new_food(snake), 0, 125


# Game state: the snake is ordered from its head (index 0) to its tail.
snake, direction, queued_direction, food, score, speed = reset()
# game_over pauses movement; timer measures time toward the next grid move.
game_over = False
timer = 0
running = True

# Main loop: handle input, update game logic when due, draw, and present a frame.
while running:
    # tick() caps rendering at 60 frames per second and reports elapsed milliseconds.
    timer += clock.tick(60)

    # Handle window close and key presses. Direction changes are queued until a move.
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if game_over and event.key in (pygame.K_SPACE, pygame.K_RETURN):
                snake, direction, queued_direction, food, score, speed = reset()
                game_over, timer = False, 0
            elif not game_over:
                # Support both arrow keys and WASD; reject an immediate 180-degree turn.
                controls = {
                    pygame.K_UP: UP, pygame.K_w: UP,
                    pygame.K_DOWN: DOWN, pygame.K_s: DOWN,
                    pygame.K_LEFT: LEFT_DIR, pygame.K_a: LEFT_DIR,
                    pygame.K_RIGHT: RIGHT, pygame.K_d: RIGHT,
                }
                wanted = controls.get(event.key)
                if wanted and wanted != (-direction[0], -direction[1]):
                    queued_direction = wanted

    # Move only after the current speed interval has elapsed.
    if not game_over and timer >= speed:
        timer = 0
        direction = queued_direction
        # Calculate the next head cell and whether it contains food.
        head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
        eating = head == food
        # If not eating, the tail moves away this turn, so entering its old cell is safe.
        body = snake if eating else snake[:-1]
        wall_hit = not (0 <= head[0] < COLS and 0 <= head[1] < ROWS)
        if wall_hit or head in body:
            game_over = True
        else:
            # Add the new head; remove the tail unless food was eaten.
            snake.insert(0, head)
            if eating:
                score += 1
                food = new_food(snake)
                # Increase movement speed with score, down to a safe minimum interval.
                speed = max(65, 125 - score * 2)
                if food is None:
                    # No empty cell remains, so the player has filled the board.
                    game_over = True
            else:
                snake.pop()

    # Draw the background, title, score, and outline around the play area.
    screen.fill(BG)
    screen.blit(font.render("SNAKE", True, DARK), (20, 18))
    score_label = small_font.render(f"SCORE  {score}", True, DARK)
    screen.blit(score_label, (WIDTH - 20 - score_label.get_width(), 23))
    pygame.draw.rect(screen, DARK, (LEFT - 3, TOP - 3, COLS * CELL + 6, ROWS * CELL + 6), 3)

    # Draw food as a small dot, then draw each snake segment (head is darker).
    if food is not None:
        pygame.draw.ellipse(screen, DARK, (LEFT + food[0] * CELL + 5, TOP + food[1] * CELL + 5, 10, 10))
    for i, (x, y) in enumerate(snake):
        color = DARK if i == 0 else GREEN
        pygame.draw.rect(screen, color, (LEFT + x * CELL + 1, TOP + y * CELL + 1, CELL - 2, CELL - 2))

    # A translucent overlay and centered labels show when play has ended.
    if game_over:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((155, 188, 15, 190))
        screen.blit(overlay, (0, 0))
        label = font.render("GAME OVER", True, DARK)
        retry = small_font.render("Press SPACE to play again", True, DARK)
        screen.blit(label, label.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 12)))
        screen.blit(retry, retry.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 18)))

    pygame.display.flip()

# Release Pygame resources after the user closes the window.
pygame.quit()
