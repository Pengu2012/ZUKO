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

ships = []

def createship():
    nom = 0
    for i in range(8):
        x = 125 * nom + 33
        y = 50
        ships.append({"image": ship, "pos": [x, y]})
        nom += 1
    
createship()



run = True

while run:
    screen.blit(background ,(0,0))
    screen.blit(zuko ,(zukox,zukoy))
    for i in pygame.event.get():
        if i.type == pygame.QUIT: 
            run = False
    for ship in ships:
        screen.blit(ship["image"], ship["pos"])
    pygame.display.update()