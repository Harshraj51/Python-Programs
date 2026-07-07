import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Superman Fly Escape 🦸‍♂️")

# Clock & font
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 30)

# Colors
SKY_BLUE = (135, 206, 250)
GRAY = (100, 100, 100)
GREEN = (50, 205, 50)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Load Superman image
superman_img = pygame.image.load("superman.png")
superman_img = pygame.transform.scale(superman_img, (60, 60))

# Player setup
player = superman_img.get_rect(center=(100, HEIGHT // 2))

# Building setup
buildings_top = []
buildings_bottom = []
speed = 5

def create_building_top():
    width = random.randint(60, 100)
    height = random.randint(60, 120)
    return pygame.Rect(WIDTH, 0, width, height)

def create_building_bottom():
    width = random.randint(60, 100)
    height = random.randint(60, 120)
    return pygame.Rect(WIDTH, HEIGHT - height, width, height)

# Initial buildings
for _ in range(5):
    buildings_top.append(create_building_top())
    buildings_bottom.append(create_building_bottom())

# Game variables
score = 0
game_over = False

# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Restart game
        if game_over and event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            buildings_top.clear()
            buildings_bottom.clear()
            for _ in range(5):
                buildings_top.append(create_building_top())
                buildings_bottom.append(create_building_bottom())
            player.centery = HEIGHT // 2
            score = 0
            game_over = False

    screen.fill(SKY_BLUE)

    if not game_over:
        # Superman follows mouse vertically
        mouse_y = pygame.mouse.get_pos()[1]
        player.centery = mouse_y

        # Move buildings
        for b in buildings_top:
            b.x -= speed
            if b.right < 0:
                buildings_top.remove(b)
                buildings_top.append(create_building_top())

        for b in buildings_bottom:
            b.x -= speed
            if b.right < 0:
                buildings_bottom.remove(b)
                buildings_bottom.append(create_building_bottom())

        # Collision detection
        for b in buildings_top + buildings_bottom:
            if player.colliderect(b):
                game_over = True

        # Update score
        score += 1

    # Draw buildings
    for b in buildings_top:
        pygame.draw.rect(screen, GRAY, b)
    for b in buildings_bottom:
        pygame.draw.rect(screen, GRAY, b)

    # Draw Superman
    screen.blit(superman_img, player)

    # Score text
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    # Game Over text
    if game_over:
        over_text = font.render("💀 GAME OVER! Press SPACE to Restart", True, RED)
        screen.blit(over_text, (WIDTH//2 - 250, HEIGHT//2))

    pygame.display.flip()
    clock.tick(60)
