import pygame as pg
import pymunk as pk
import math
from Maze import Maze
from Ball import Ball

#pygame init

pg.init()
pg.mixer.init()

pg.joystick.init()
Effect = pg.mixer.Sound('Assets/mazesound2.wav')
Joysticks = {}
Screen = pg.display.set_mode((1080, 920))
pg.mixer.music.load("Assets/reggaeball.wav")
Clock = pg.time.Clock()
Running = True
for i in range(pg.joystick.get_count()): #counts through connected controllers (obviously only one is involved in this game)
    joy = pg.joystick.Joystick(i)
    Joysticks[joy.get_instance_id()] = joy
    print(f"Controller Detected: {joy.get_name()}")
CenterX = 1080// 2
CenterY = 920// 2

pg.mixer.music.set_volume(0.25)
pg.mixer.music.play(-1)
#pymunk init
#space
Space = pk.Space()
Space.gravity = (0, 980)

#bodys
#maze body
MBody = pk.Body(body_type=pk.Body.KINEMATIC)
MBody.position = (CenterX, CenterY)

#ball body
#BBody = pk.Body(body_type=pk.Body.DYNAMIC, mass=2, moment=1)
BBody = pk.Body(body_type=pk.Body.DYNAMIC, mass=2, moment=pk.moment_for_circle(2, 0, 10))
BBody.position = (CenterX, CenterY)

#class init
Maze = Maze(MBody.position.x, MBody.position.y)
Ball = Ball(MBody.position.x, MBody.position.y)

#shapes
#maze shape
MShape = Maze.generateCollisionMap(MBody)
for shape in MShape:           #adds friction and elasticity to the ball, feel free to mess with these vals
    shape.elasticity = 0.0
    shape.friction = 0.8
#ball shape
BShape = pk.Circle(BBody, radius=10)
BShape.elasticity = 5.0
BShape.friction = 0.8

#add everything to the space
Space.add(MBody, *MShape, BBody, BShape)

#constants
RotationRate = 4.0
Tick = 180
Deadzone = 0.2 #neutralizes potential stick drift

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

    if keys[pg.K_l]:
        BBody.position = (CenterX, CenterY)

    for joy in Joysticks.values(): #gets inputs from horizontal joystick axis, and L/R dpad buttons

        if joy.get_numaxes() > 0:
            axis_x = joy.get_axis(0)
            if abs(axis_x) > Deadzone:
                return axis_x


        if joy.get_numhats() > 0:
            hat_x, _ = joy.get_hat(0)
            if hat_x != 0:
                return hat_x

    else:
        return 0

def Rotate(inp, dt):
    global CurrRot, RotT, dRot, IsRotating, StopVelocity

    if inp != 0:
        if RotT < 1:
            RotT += dt * RotTMultiplier
            #IsRotating = True
            StopVelocity = False
        rot = Lerp(MinRot, MaxRot, RotT) * inp * (dt * 60)
        if not IsRotating:
            Effect.play(fade_ms = 300) #uses fade_ms to fade to soften the fade in of sound
            IsRotating = True
    else:
        IsRotating = False
        RotT = 0
        rot = dRot * 0.85
        Effect.fadeout(300) #Effect.fadeout fades the sound back out in ms

    #rot = Lerp(MinRot, MaxRot, RotT) * inp
    CurrRot += rot
    dRot = rot

    if math.fabs(CurrRot) > 360:
        CurrRot = 0

def Lerp(a, b, t):
    return a + t * (b - a)

#def StopVel():
    BBody.velocity = (0, 0)
    BBody.angular_velocity = 0

def Main(dt):
    global IsRotating, StopVelocity
    MBody.angular_velocity = math.radians(dRot) / dt
    safe_dt = min(dt, 1 / 60)
    inp = Inputs()
    Rotate(inp, dt)
    Maze.rotate(math.radians(dRot) / safe_dt, CurrRot, MBody, Screen)
    Space.step(safe_dt)

    if inp == 0 and BBody.velocity.y < 0:
        BBody.velocity = (BBody.velocity.x * 0.9 , BBody.velocity.y * 0.5)
    #if IsRotating == False and StopVelocity == False:
        #StopVel()
        #StopVelocity = True

    #print(StopVelocity)

while Running:
    dt = Clock.tick(Tick) / 1000
    Screen.fill("white")
    Main(dt)

    for event in pg.event.get():
        if event.type == pg.QUIT:
            Running = False
    Ball.Draw(round(BBody.position.x), round(BBody.position.y), Screen)
    pg.display.flip()
    #Clock.tick(Tick)
pg.quit()