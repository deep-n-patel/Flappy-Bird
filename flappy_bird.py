import pygame
import random
import sys

pygame.init()

# Screen
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

clock = pygame.time.Clock()
FPS = 60

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
BLUE = (135, 206, 235)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)

# Fonts
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 48)

# Bird
bird_x = 50
bird_radius = 15
gravity = 0.5
jump_strength = -8

# Base pipe values
BASE_PIPE_SPEED = 3
BASE_PIPE_GAP = 150
MIN_PIPE_GAP = 100
MAX_PIPE_SPEED = 7
pipe_width = 60

def get_difficulty(score):
    speed = min(BASE_PIPE_SPEED + score * 0.1, MAX_PIPE_SPEED)
    gap = max(BASE_PIPE_GAP - score * 2, MIN_PIPE_GAP)
    return speed, gap

def create_pipe(gap):
    height = random.randint(100, HEIGHT - gap - 100)
    return {
        "top": pygame.Rect(WIDTH, 0, pipe_width, height),
        "bottom": pygame.Rect(WIDTH, height + gap, pipe_width, HEIGHT),
        "scored": False
    }

def draw_button(rect, text):
    pygame.draw.rect(screen, GRAY, rect, border_radius=8)
    pygame.draw.rect(screen, BLACK, rect, 2, border_radius=8)
    label = font.render(text, True, BLACK)
    screen.blit(
        label,
        (rect.centerx - label.get_width() // 2,
         rect.centery - label.get_height() // 2)
    )

def reset_game():
    return {
        "bird_y": HEIGHT // 2,
        "bird_velocity": 0,
        "pipes": [],
        "score": 0
    }

# Buttons
start_button = pygame.Rect(120, 260, 160, 50)
restart_button = pygame.Rect(120, 330, 160, 50)

# States
START = "start"
PLAYING = "playing"
GAME_OVER = "game_over"

state = START
game = reset_game()

while True:
    clock.tick(FPS)
    screen.fill(BLUE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if state == START and event.type == pygame.MOUSEBUTTONDOWN:
            if start_button.collidepoint(event.pos):
                game = reset_game()
                state = PLAYING

        if state == GAME_OVER and event.type == pygame.MOUSEBUTTONDOWN:
            if restart_button.collidepoint(event.pos):
                game = reset_game()
                state = PLAYING

        if state == PLAYING and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                game["bird_velocity"] = jump_strength

    # ---------------- START SCREEN ----------------
    if state == START:
        title = big_font.render("Flappy Bird", True, BLACK)
        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 180))
        draw_button(start_button, "Start Game")

    # ---------------- PLAYING ----------------
    elif state == PLAYING:
        pipe_speed, pipe_gap = get_difficulty(game["score"])

        # Spawn pipes
        if not game["pipes"] or game["pipes"][-1]["top"].x < WIDTH - 200:
            game["pipes"].append(create_pipe(pipe_gap))

        # Bird physics
        game["bird_velocity"] += gravity
        game["bird_y"] += game["bird_velocity"]

        bird_rect = pygame.Rect(
            bird_x - bird_radius,
            game["bird_y"] - bird_radius,
            bird_radius * 2,
            bird_radius * 2
        )

        pygame.draw.circle(screen, WHITE, (bird_x, int(game["bird_y"])), bird_radius)

        # Pipes
        for pipe in game["pipes"]:
            pipe["top"].x -= pipe_speed
            pipe["bottom"].x -= pipe_speed

            pygame.draw.rect(screen, GREEN, pipe["top"])
            pygame.draw.rect(screen, GREEN, pipe["bottom"])

            # Collision
            if bird_rect.colliderect(pipe["top"]) or bird_rect.colliderect(pipe["bottom"]):
                state = GAME_OVER

            # Scoring
            if not pipe["scored"] and pipe["top"].right < bird_x:
                pipe["scored"] = True
                game["score"] += 1

        # Remove offscreen pipes
        game["pipes"] = [p for p in game["pipes"] if p["top"].x > -pipe_width]

        # Screen bounds
        if game["bird_y"] < 0 or game["bird_y"] > HEIGHT:
            state = GAME_OVER

        # HUD
        score_text = font.render(f"Score: {game['score']}", True, BLACK)
        speed_text = font.render(f"Speed: {pipe_speed:.1f}", True, BLACK)
        screen.blit(score_text, (10, 10))
        screen.blit(speed_text, (10, 40))

    # ---------------- GAME OVER ----------------
    elif state == GAME_OVER:
        over = big_font.render("Game Over", True, BLACK)
        score = font.render(f"Score: {game['score']}", True, BLACK)

        screen.blit(over, (WIDTH // 2 - over.get_width() // 2, 200))
        screen.blit(score, (WIDTH // 2 - score.get_width() // 2, 260))
        draw_button(restart_button, "Restart")

    pygame.display.update()
