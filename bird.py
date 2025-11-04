# 2024184023 이산하

from pico2d import load_image
from random import randint

import game_framework

image_width = 184
image_height = 168

PIXEL_PER_METER = (10.0 / 0.3)
BIRD_SPEED_KMPH = 80.0
BIRD_SPEED_MPM = (BIRD_SPEED_KMPH * 1000.0 / 60.0)
BIRD_SPEED_MPS = (BIRD_SPEED_MPM / 60.0)
BIRD_SPEED_PPS = (BIRD_SPEED_MPS * PIXEL_PER_METER)

TIME_PER_ACTION = 0.3
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 14

BIRD_DRAW_WIDTH = PIXEL_PER_METER * 2
BIRD_DRAW_HEIGHT = PIXEL_PER_METER * 2

class Bird:
    image = None

    def __init__(self):
        if Bird.image == None:
            Bird.image = load_image('bird_animation.png')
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
                int(self.frame) % 5 * image_width,
                (2 - int(self.frame) // 5) * image_height,
                image_width, image_height,
                self.x, self.y,
                BIRD_DRAW_WIDTH, BIRD_DRAW_HEIGHT
            )
        else:
            self.image.clip_composite_draw(
                int(self.frame) % 5 * image_width,
                (2 - int(self.frame) // 5) * image_height,
                image_width, image_height,
                0, 'h',
                self.x, self.y,
                BIRD_DRAW_WIDTH, BIRD_DRAW_HEIGHT
            )

    def update(self):
        self.frame = (self.frame + FRAMES_PER_ACTION * ACTION_PER_TIME * game_framework.frame_time) % 14
        self.x += self.dir * BIRD_SPEED_PPS * game_framework.frame_time

        if self.x < 0 + BIRD_DRAW_WIDTH // 2:
            self.dir = 1
            self.x = 0 + BIRD_DRAW_WIDTH // 2
        elif self.x > 1600 - BIRD_DRAW_WIDTH // 2:
            self.dir = -1
            self.x = 1600 - BIRD_DRAW_WIDTH // 2
