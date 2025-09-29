import pgzrun

HEIGHT = 400
WIDTH = 400
TITLE = "Flappy Ball"

class Ball() :
    def __init__(self):
        self.x = 200
        self.y = 200
        self.radius = 20
        self.vx = 50
        self.vy = 0
        self.color = "red"
    def draw(self):
        screen.draw.filled_circle((self.x,self.y), self.radius, self.color)        
gravity = 50


flappyball = Ball()

def draw() :
    screen.fill("black")
    flappyball.draw()



def update(dt) :
    uy = flappyball.vy
    flappyball.vy += dt * gravity
    flappyball.y += (uy + flappyball.vy)/ 2 * dt
    flappyball.x += flappyball.vx * dt
    if flappyball.x >= 380 :
        flappyball.vx *= -1
    if flappyball.x <= 20 :
        flappyball.vx *= -1    
    if flappyball.y >= 380 :
        flappyball.y = 380
        flappyball.vy *= -0.9
        
    

pgzrun.go()
    