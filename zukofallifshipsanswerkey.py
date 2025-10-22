import pygame
import random

pygame.init()
WIDTH = 900
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Falling Ships Game")

# Load images
zuko = pygame.image.load("ZUKOfallingSHIPS/Zuko.png")
background = pygame.image.load("ZUKOfallingSHIPS/Background.png")
ship = pygame.image.load("ZUKOfallingSHIPS/Ships.png")
fire = pygame.image.load("ZUKOfallingSHIPS/Fire.png")

# Player setup
zukox = 450
zukoy = 500
zuko_rect = zuko.get_rect(center=(zukox, zukoy))
fire_rect = fire.get_rect(center=(zukox, zukoy - 50))
fireball = False

# Create ships
ships = []
def create_ships():
    for i in range(8):
        x = 125 * i + 33
        y = 50
        rect = ship.get_rect(center=(x, y))
        ships.append(rect)
create_ships()

run = True
clock = pygame.time.Clock()
while run:
    screen.blit(background, (0, 0))
    screen.blit(zuko, zuko_rect)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    keys = pygame.key.get_pressed()
    # Move player
    if keys[pygame.K_LEFT]:
        zuko_rect.x -= 5
    if keys[pygame.K_RIGHT]:
        zuko_rect.x += 5

    # Fireball logic
    if keys[pygame.K_SPACE] and not fireball:
        fire_rect.center = (zuko_rect.centerx, zuko_rect.top)
        fireball = True

    if fireball:
        fire_rect.y -= 10
        screen.blit(fire, fire_rect)
        if fire_rect.bottom < 0:
            fireball = False

    # Move ships downward
    for rect in ships:
        rect.y += 1
        screen.blit(ship, rect)

    pygame.display.update()
    clock.tick(60)

pygame.quit()