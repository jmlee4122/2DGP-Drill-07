from pico2d import *

import random

# from pygame.examples.go_over_there import Ball


class Grass:
    def __init__(self):
        self.image = load_image('grass.png')

    def draw(self):
        self.image.draw(400, 30)

    def update(self):
        pass

class Boy:
    def __init__(self):
        self.image = load_image('run_animation.png')
        self.x = random.randint(100, 700)
        self.frame = random.randint(0, 7)

    def draw(self):
        self.image.clip_draw(self.frame * 100, 0, 100, 100, self.x, 90)

    def update(self):
        self.x += 5
        self.frame = (self.frame + 1) % 8

class Zombie:
    def __init__(self):
        self.image = load_image('zombie_run_animation.png')
        self.x = 0
        self.frame = random.randint(0, 9)

    def draw(self):
        self.image.clip_draw(self.frame * 430, 0, 430, 500, self.x, 150, 200, 200)

    def update(self):
        self.x += 5
        self.frame = (self.frame + 1) % 10

class Ball:
    def __init__(self):
        if random.randint(1, 2) == 1:
            self.image = load_image('ball21x21.png')
        else:
            self.image = load_image('ball41x41.png')
        self.x = random.randint(100, 700)
        self.y = 599
        self.pace = random.randint(5, 15)

    def draw(self):
        self.image.draw(self.x, self.y)

    def update(self):
        if self.y - self.pace < 60:
            self.y = 60
        else:
            self.y -= self.pace

def handle_events():
    global running
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False

def reset_world():
    global running
    running = True

    global world
    world = []

    grass = Grass()  # Grass 도장을 이용해서 grass 객체 생성
    world.append(grass)

    team = [Boy() for _ in range(11)]
    world += team

    zombie = Zombie()
    world.append(zombie)

    ball = [Ball() for _ in range(20)]
    world += ball

def update_world():
    for game_object in world:
        game_object.update()

def render_world():
    clear_canvas()
    for game_object in world:
        game_object.draw()
    update_canvas()

open_canvas()
reset_world()

while running:
    handle_events()
    update_world()
    render_world()
    delay(0.05)

close_canvas()
