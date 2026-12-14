import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Highway Car Racing")

clock = pygame.time.Clock()

# Colors
BLACK = (20, 20, 20)
WHITE = (255, 255, 255)
GREEN = (30, 150, 50)
GRAY = (70, 70, 70)
YELLOW = (255, 220, 0)
RED = (255, 0, 0)
BLUE = (0, 100, 255)

font = pygame.font.SysFont("Arial", 30)
big_font = pygame.font.SysFont("Arial", 50)

# Road settings
ROAD_LEFT = 120
ROAD_WIDTH = 360

# Player car
player = pygame.Rect(276, 570, 48, 85)

# Enemy cars
enemies = []

# Game variables
score = 0
high_score = 0
speed = 6
game_over = False
running = True
road_line_y = 0

def reset_game():
    global player, enemies, score, speed
    global game_over, road_line_y

    player = pygame.Rect(276, 570, 48, 85)
    enemies = []
    score = 0
    speed = 6
    game_over = False
    road_line_y = 0

def draw_car(rect, color):
    pygame.draw.rect(screen, color, rect, border_radius=8)

    # Windows
    pygame.draw.rect(
        screen, WHITE,
        (rect.x + 9, rect.y + 12, 30, 20),
        border_radius=4
    )

    # Wheels
    pygame.draw.rect(
        screen, BLACK,
        (rect.x - 5, rect.y + 15, 7, 20)
    )
    pygame.draw.rect(
        screen, BLACK,
        (rect.x + 46, rect.y + 15, 7, 20)
    )
    pygame.draw.rect(
        screen, BLACK,
        (rect.x - 5, rect.y + 55, 7, 20)
    )
    pygame.draw.rect(
        screen, BLACK,
        (rect.x + 46, rect.y + 55, 7, 20)
    )

def draw_road():
    screen.fill(GREEN)

    # Road
    pygame.draw.rect(
        screen, GRAY,
        (ROAD_LEFT, 0, ROAD_WIDTH, HEIGHT)
    )

    # Road borders
    pygame.draw.rect(
        screen, WHITE,
        (ROAD_LEFT, 0, 5, HEIGHT)
    )
    pygame.draw.rect(
        screen, WHITE,
        (ROAD_LEFT + ROAD_WIDTH - 5, 0, 5, HEIGHT)
    )

    # Lane markings
    for y in range(-40, HEIGHT, 100):
        pygame.draw.rect(
            screen, YELLOW,
            (295, y + road_line_y, 8, 50)
        )

def create_enemy():
    x = random.choice([195, 276, 357])
    enemy = pygame.Rect(x, -100, 48, 85)
    enemies.append(enemy)

# Main game loop
enemy_timer = 0

while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if not game_over:

                if event.key == pygame.K_LEFT:
                    player.x -= 81

                if event.key == pygame.K_RIGHT:
                    player.x += 81

            else:
                if event.key == pygame.K_r:
                    reset_game()
                    enemy_timer = 0

    if not game_over:

        # Keep player on road
        player.x = max(ROAD_LEFT + 10,
                       min(player.x, ROAD_LEFT + ROAD_WIDTH - 58))

        # Increase road speed
        road_line_y += speed
        if road_line_y >= 100:
            road_line_y = 0

        # Create enemy cars
        enemy_timer += 1

        if enemy_timer >= 55:
            create_enemy()
            enemy_timer = 0

        # Move enemy cars
        for enemy in enemies:
            enemy.y += speed

        # Remove cars outside screen
        for enemy in enemies[:]:
            if enemy.y > HEIGHT:
                enemies.remove(enemy)
                score += 10

        # Collision detection
        for enemy in enemies:
            if player.colliderect(enemy):
                game_over = True

        # Increase speed
        speed = 6 + score // 100
        high_score = max(high_score, score)

    # Draw everything
    draw_road()

    draw_car(player, BLUE)

    for enemy in enemies:
        draw_car(enemy, RED)

    # Score display
    score_text = font.render(
        f"Score: {score}", True, WHITE
    )
    screen.blit(score_text, (10, 10))

    high_text = font.render(
        f"Best: {high_score}", True, WHITE
    )
    screen.blit(high_text, (430, 10))

    # Game over screen
    if game_over:

        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))

        title = big_font.render(
            "GAME OVER", True, RED
        )

        final_score = font.render(
            f"Your Score: {score}", True, WHITE
        )

        restart = font.render(
            "Press R to Restart", True, YELLOW
        )

        screen.blit(
            title,
            (WIDTH // 2 - title.get_width() // 2, 250)
        )

        screen.blit(
            final_score,
            (WIDTH // 2 - final_score.get_width() // 2, 330)
        )

        screen.blit(
            restart,
            (WIDTH // 2 - restart.get_width() // 2, 390)
        )

    pygame.display.update()

pygame.quit()
sys.exit()