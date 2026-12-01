import pygame as pg
#dwadwa

class Ball(pg.sprite.Sprite):
    def __init__(self, x, y):
        pg.sprite.Sprite.__init__(self)


        self.image = pg.image.load("Assets/ball.png")
        self.cleanImage = pg.image.load("Assets/ball.png")
        self.mask = pg.mask.from_surface(self.image)
        self.rect = self.image.get_rect(center=(x, y))

    def moveball(self, speedx, speedy):
        self.mask = pg.mask.from_surface(self.image)
        self.rect.x += speedx
        self.rect.y += speedy
