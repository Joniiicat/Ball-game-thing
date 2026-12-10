import pygame as pg
import pymunk as pk
import math
from Maze import Maze
from Ball import Ball

#pygame init
pg.init()
Screen = pg.display.set_mode((1080, 920))
Clock = pg.time.Clock()
Running = True

CenterX = 1080// 2
CenterY = 920// 2

#pymunk init
#space
Space = pk.Space()
Space.gravity = (0, 1800)

#bodys
#maze body
MBody = pk.Body(body_type=pk.Body.KINEMATIC)
MBody.position = (CenterX, CenterY)

#ball body
BBody = pk.Body(body_type=pk.Body.DYNAMIC, mass=2, moment=1)
BBody.position = (CenterX, CenterY)

#class init
Maze = Maze(MBody.position.x, MBody.position.y)
Ball = Ball(MBody.position.x, MBody.position.y)

#shapes
#maze shape
MShape = Maze.generateCollisionMap(MBody)

#ball shape
BShape = pk.Circle(BBody, radius=10)

#add everything to the space
Space.add(MBody, *MShape, BBody, BShape)

#constants
RotationRate = 4.0
Tick = 180

#global Vars
#maze
CurrRot = 0.0
dRot = 0.0
MaxRot = 1.5
MinRot = 0.2
RotT = 0.0
RotTMultiplier = 1

IsRotating = False
StopVelocity = False

def Inputs():
    keys = pg.key.get_pressed()
    if keys[pg.K_a]:
        return -1

    elif keys[pg.K_d]:
        return 1

    else:
        return 0

def Rotate(inp, dt):
    global CurrRot, RotT, dRot, IsRotating, StopVelocity

    if inp != 0:
        if RotT < 1:
            RotT += dt * RotTMultiplier
            IsRotating = True
            StopVelocity = False
        #effect.play()
    else:
        IsRotating = False
        RotT = 0
        #effect.stop()

    rot = Lerp(MinRot, MaxRot, RotT) * inp
    CurrRot += rot
    dRot = rot

    if math.fabs(CurrRot) > 360:
        CurrRot = 0

def Lerp(a, b, t):
    return a + t * (b - a)

def StopVel():
    BBody.velocity = (0, 0)
    BBody.angular_velocity = 0

def Main(dt):
    global IsRotating, StopVelocity

    Space.step(dt)
    inp = Inputs()
    Rotate(inp, dt)
    Maze.rotate(math.radians(dRot)/dt, CurrRot, MBody, Screen)

    if IsRotating == False and StopVelocity == False:
        StopVel()
        StopVelocity = True

    print(StopVelocity)

while Running:
    dt = Clock.tick(Tick) / 1000
    Screen.fill("white")
    Main(dt)

    for event in pg.event.get():
        if event.type == pg.QUIT:
            Running = False
    Ball.Draw(round(BBody.position.x), round(BBody.position.y), Screen)
    pg.display.flip()
    Clock.tick(Tick)
pg.quit()