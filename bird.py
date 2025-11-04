from pico2d import load_image
from random import randint

image_width = 184
image_height = 168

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
        if self.dir == 1:
            self.image.clip_draw(
                self.frame % 5 * image_width,
                (2 - self.frame // 5) * image_height,
                image_width, image_height,
                self.x, self.y
            )
        else:
            self.image.clip_composite_draw(
                self.frame % 5 * image_width,
                (2 - self.frame // 5) * image_height,
                image_width, image_height,
                0, 'h',
                self.x, self.y
            )

    def update(self):
        self.frame = (self.frame + 1) % 15
        self.x += self.dir * 10
        if self.x < 0 + image_width // 2:
            self.dir = 1
        elif self.x > 800 - image_width // 2:
            self.dir = -1