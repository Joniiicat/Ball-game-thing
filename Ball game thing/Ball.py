import pygame as pg
import pymunk

ball_surface = pg.image.load("Assets/ball.png")

class Ball1(pg.sprite.Sprite):
    def __init__(self, x, y, body, space):
        pg.sprite.Sprite.__init__(self)


        self.image = pg.image.load("Assets/ball.png")
        self.cleanImage = pg.image.load("Assets/ball.png")
        self.mask = pg.mask.from_surface(self.image)
        self.rect = self.image.get_rect(center=(x, y))

    def create_ball(x, y, space):
        body = pymunk.Body(1, 100, pymunk.Body.DYNAMIC)
        body.position = x, y
        shape = pymunk.Circle(body, 20)
        space.add(body, shape)
        return shape

    def draw_ball(balls, screen):
        for ball in balls:
            pos_x = int(ball.body.position.x)
            pos_y = int(ball.body.position.y)
            ball_rect = ball_surface.get_rect(center=(pos_x, pos_y))
            screen.blit(ball_surface, ball_rect)

    def moveball(self, speedx, speedy):
        self.mask = pg.mask.from_surface(self.image)
        self.rect.x += speedx
        self.rect.y += speedy


class Ball(pg.sprite.Sprite):
    def __init__(self, x, y):
        pg.sprite.Sprite.__init__(self)

        self.image = pg.image.load("Assets/ball.png")
        self.mask = pg.mask.from_surface(self.image)
        pg.draw.circle(self.image, 'red', (20, 20), 0.00001)
        self.rect = self.image.get_rect(center=(x, y))

    def Draw(self, newX, newY, screen):
        self.rect.center = (round(newX), round(newY))
        screen.blit(self.image, self.rect)