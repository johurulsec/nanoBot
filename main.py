import pygame
from environment import Environment
from config import *

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Nanobot Drug Delivery Simulation")

clock = pygame.time.Clock()

env = Environment()

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0,0,0))

    env.update()

    for cell in env.cancer_cells:
        if not cell.destroyed:
            pygame.draw.circle(screen,(255,0,0),(int(cell.x),int(cell.y)),10)

    for bot in env.nanobots:
        pygame.draw.circle(screen,(0,255,255),(int(bot.x),int(bot.y)),5)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
