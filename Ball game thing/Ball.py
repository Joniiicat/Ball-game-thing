import pygame as pg

ball_surface = pg.image.load("Assets/ball.png")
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