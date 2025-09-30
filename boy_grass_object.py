from pico2d import *
import random

from pygame.examples.go_over_there import Ball


class Grass:
    pass

class Boy:
    pass

class Zombie:
    pass

class Ball:
    pass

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
