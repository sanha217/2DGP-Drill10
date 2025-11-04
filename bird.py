from pico2d import load_image
from random import randint

class bird:
    image = None

    def __init__(self):
        if bird.image == None:
            bird.image = load_image('bird_animation.png')
        self.x = randint(50, 750)
        self.y = randint(500, 550)
        self.frame = randint(0, 13)
        if randint(0, 1):
            self.dir = 1
        else:
            self.dir = -1

    def draw(self):
        pass

    def update(self):
        pass