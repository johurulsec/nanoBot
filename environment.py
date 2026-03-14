import random
from nanobot import Nanobot
from cancer_cell import CancerCell
from config import *

class Environment:

    def __init__(self):

        self.nanobots = []
        self.cancer_cells = []

        for _ in range(NUM_NANOBOTS):
            x = random.randint(0, WIDTH)
            y = random.randint(0, HEIGHT)
            self.nanobots.append(Nanobot(x,y))

        for _ in range(NUM_CANCER_CELLS):
            x = random.randint(0, WIDTH)
            y = random.randint(0, HEIGHT)
            self.cancer_cells.append(CancerCell(x,y))

    def update(self):

        for bot in self.nanobots:
            bot.update(self.cancer_cells)
