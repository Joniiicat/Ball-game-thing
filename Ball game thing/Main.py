import pygame as pg
import pymunk.pygame_util
from pygame.sprite import collide_mask

import Physics
from pygame import sprite
import math

from Maze import Maze
from Ball import Ball

pg.mixer.init()

effect = pg.mixer.Sound('Assets/mazesound.wav')

center_x = 1080// 2
center_y =  920// 2

#pymunk setup
space = pymunk.Space()
surface = pg.Surface((10,10))
options = pymunk.pygame_util.DrawOptions(surface)
space.gravity = (0, 1000)
body = pymunk.Body(mass=1, moment=10)
shape = pymunk.Circle(body, radius=15)
mazeBody = pymunk.Body(mass=1, moment=10)
body.position = (0, 0) # will be positioned in the top left corner
mazeBody.position = (0,0)
space.debug_draw(options)


balls = []
balls.append(Ball.create_ball(center_x, center_y, space))


#initialisation
pg.init()
screen = pg.display.set_mode((1080, 920))
clock = pg.time.Clock()
running = True
Gamepieces = sprite.Group(Maze(center_x,center_y))
ball_surface = pg.image.load("Assets/ball.png")
#Constants
RotationRate = 4.0
Tick = 60

#global Vars
#maze
CurrRot = 0.0
MaxRot = 4.0
MinRot = 0.2
RotT = 0.0
RotTMultiplier = 1
IsRotating = False
maze = Gamepieces.sprites()[0]

#ball
ballspeedx = 0
ballspeedy = -5

shapes = maze.generateCollisionMap(surface, mazeBody)
space.add(mazeBody, *shapes)

def Inputs():
    keys = pg.key.get_pressed()
    if keys[pg.K_a]:
        return -1
        
    elif keys[pg.K_d]:
        return 1
        
    else:
        return 0

def Rotate(inp, dt):
    global CurrRot, RotT

    if inp != 0:
        if RotT < 1:
            RotT += dt * RotTMultiplier
        effect.play()
    else:
        RotT = 0
        effect.stop()

    rot = Lerp(MinRot, MaxRot, RotT) * inp
    CurrRot += rot

    if math.fabs(CurrRot) > 360:
        CurrRot = 0

def Lerp(a, b, t):
    return a + t * (b - a)

#Main Loop
while running:
    dt = clock.tick(Tick) / 1000
    #print(dt)
    inp = Inputs()
    space.step(dt)
    maze = Gamepieces.sprites()[0]
    Rotate(inp, dt)
    maze.rotate(CurrRot)

    #Closes the pygame instance when you close the window
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
    screen.fill("white")
    Ball.draw_ball(balls, screen)
    Gamepieces.draw(screen)
    pg.display.flip()
    clock.tick(Tick)
pg.quit()