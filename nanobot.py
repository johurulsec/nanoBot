import random
import math
from config import BOT_SPEED, DETECTION_RADIUS

class Nanobot:

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.target = None
        self.delivered = False

    def move_random(self):
        self.x += random.uniform(-BOT_SPEED, BOT_SPEED)
        self.y += random.uniform(-BOT_SPEED, BOT_SPEED)

    def detect_target(self, cancer_cells):
        for cell in cancer_cells:
            dist = math.sqrt((self.x-cell.x)**2 + (self.y-cell.y)**2)

            if dist < DETECTION_RADIUS:
                self.target = cell
                return

    def move_to_target(self):

        if self.target and not self.delivered:

            dx = self.target.x - self.x
            dy = self.target.y - self.y
            dist = math.sqrt(dx**2 + dy**2)

            if dist < 5:
                self.delivered = True
                self.target.destroyed = True
                return

            self.x += dx/dist * BOT_SPEED
            self.y += dy/dist * BOT_SPEED

    def update(self, cancer_cells):

        if not self.target:
            self.detect_target(cancer_cells)
            self.move_random()
        else:
            self.move_to_target()
