import pgzrun
import random

WIDTH = 1000
HEIGHT = 600
gravity = 2000
class Ball:
    def __init__(self):
        self.radius = 50
        self.xcoords = 0 + self.radius
        self.ycoords = 0 + self.radius
        self.velocityx = 100
        self.velocityy = 000
        self.R = random.randint(1, 255)
        self.G = random.randint(1, 255)
        self.B = random.randint(1, 255)



    def draw(self):
        screen.fill('Black')
        screen.draw.filled_circle((self.xcoords, self.ycoords), (self.radius), (self.R, self.G, self.B))
        

ball = Ball()



def draw():
    ball.draw()

def update(dt):
    InitialVelocityY = ball.velocityy
    ball.velocityy = InitialVelocityY + gravity*dt
    ball.ycoords = ball.ycoords + ((InitialVelocityY+ball.velocityy)/2)*dt
    ball.xcoords = ball.xcoords + ball.velocityx*dt
    
pgzrun.go()