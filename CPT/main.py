import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 800, 600
PLAYER_SIZE = 50
ENEMY_SIZE = 50
BULLET_SIZE = 10
FPS = 60

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# Create the screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Shooting Game")

# Clock to control the frame rate
clock = pygame.time.Clock()

# Player
player = pygame.Rect(WIDTH // 2 - PLAYER_SIZE // 2, HEIGHT - 2 * PLAYER_SIZE, PLAYER_SIZE, PLAYER_SIZE)
player_speed = 5

# Bullets
bullets = []

# Enemies
enemies = []


def spawn_enemy():
    enemy = pygame.Rect(random.randint(0, WIDTH - ENEMY_SIZE), 0, ENEMY_SIZE, ENEMY_SIZE)
    enemies.append(enemy)


def draw_elements():
    screen.fill(WHITE)
    pygame.draw.rect(screen, RED, player)

    for bullet in bullets:
        pygame.draw.rect(screen, RED, bullet)

    for enemy in enemies:
        pygame.draw.rect(screen, RED, enemy)

    pygame.display.flip()


# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                # Shoot a bullet
                bullet = pygame.Rect(player.centerx - BULLET_SIZE // 2, player.top - BULLET_SIZE, BULLET_SIZE,
                                     BULLET_SIZE)
                bullets.append(bullet)

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0:
        player.move_ip(-player_speed, 0)
    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.move_ip(player_speed, 0)

    # Move bullets
    bullets = [bullet.move(0, -5) for bullet in bullets]

    # Move enemies
    enemies = [enemy.move(0, 2) for enemy in enemies]

    # Spawn new enemies
    if random.randint(0, 100) < 2:
        spawn_enemy()

    # Check for collisions
    for bullet in bullets:
        for enemy in enemies:
            if bullet.colliderect(enemy):
                bullets.remove(bullet)
                enemies.remove(enemy)

    # Remove bullets that are out of the screen
    bullets = [bullet for bullet in bullets if bullet.top > 0]

    # Remove enemies that are out of the screen
    enemies = [enemy for enemy in enemies if enemy.bottom < HEIGHT]

    # Draw elements
    draw_elements()

    # Set the frame rate
    clock.tick(FPS)
