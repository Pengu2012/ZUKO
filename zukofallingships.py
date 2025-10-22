import pygame
from pygame.locals import *
import random
import pgzrun
pygame.init()
WIDTH = 900
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH,HEIGHT))
screen.fill("white")
pygame.display.set_caption("fallingshipsgame")

zukox = 450
zukoy = 500
zuko = pygame.image.load("ZUKOfallingSHIPS/Zuko.png")
background = pygame.image.load("ZUKOfallingSHIPS/Background.png")
ship = pygame.image.load("ZUKOfallingSHIPS/Ships.png")
fire = pygame.image.load("ZUKOfallingSHIPS/Fire.png")
zukorect = zuko.get_rect(center = (zukox,zukoy))
firerect = fire.get_rect(center = (zukox,zukoy-50))
fireball = False


ships = []

def createship():
    nom = 0
    for i in range(8):
        x = 125 * nom + 33
        y = 50
        rect = ship.get_rect(center=(x, y))
        ships.append(rect)
        nom += 1
    
createship()

run = True

while run:
    screen.blit(background ,(0,0))
    screen.blit(zuko ,(zukox,zukoy))
    for i in pygame.event.get():
        if i.type == pygame.QUIT: 
            run = False
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        zukox -= 2.5
    if keys[pygame.K_RIGHT]:
        zukox += 2.5
    
    if keys[pygame.K_SPACE]:
        firerect.center = (zukorect.centerx, zukorect.top)
        fireball = True
    if fireball :
        firerect.y -= 5
        if firerect.bottom < 0:
            fireball = False
    if fireball :
        screen.blit(fire,firerect)

    for i in ships:
        i.y += 0.5
        screen.blit(ship,i) # Adds the ships on the screen one by one (from the list ships(line19))
    pygame.display.update()