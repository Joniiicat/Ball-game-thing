import pygame as pg
import pymunk as pk
import pymunk.autogeometry
import math

class Maze(pg.sprite.Sprite):
    def __init__(self, x, y):
        pg.sprite.Sprite.__init__(self)

        self.x = x
        self.y = y
        self.cleanimage = pg.image.load("Assets/mazetest2t.png")
        self.image = pg.image.load("Assets/mazetest2t.png")
        self.mask = pg.mask.from_surface(self.image)
        self.rect = self.image.get_rect(center=(x, y))
        self.surface = self.image.convert_alpha()

    def rotate(self, angVel, angle, body, screen):
        self.image = pg.transform.rotate(self.cleanimage, -angle)
        self.rect = self.image.get_rect(center=(self.x, self.y))
        body.angular_velocity = angVel
        screen.blit(self.image, self.rect)

    def generateCollisionMap(self, body: pk.Body, tolerance: float = 2.0):
        width, height = self.surface.get_size()
        mask = pg.mask.from_surface(self.surface)\

        def sample_func(point):
            x = int(min(max(point[0], 0), width - 1))
            y = int(min(max(point[1], 0), height - 1))
            return mask.get_at((x, y))

        bb = pk.BB(0,0, width-1, height-1)
        polyLineSet = pk.autogeometry.march_hard(bb, width, height, 0.5, sample_func)
        shapes = []
        centerOffset = pk.Vec2d(width/2, height/2)

        for polyLine in polyLineSet:
            simplified = pymunk.autogeometry.simplify_curves(polyLine, tolerance)
            convexHulls = pymunk.autogeometry.convex_decomposition(simplified, tolerance)
            for hull in convexHulls:
                centeredVerts = [pymunk.Vec2d(v.x, v.y) - centerOffset for v in hull]
                if len(centeredVerts) >= 3:
                    poly = pymunk.Poly(body, centeredVerts)
                    shapes.append(poly)

        return shapes

