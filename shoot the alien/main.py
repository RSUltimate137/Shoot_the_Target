import pgzrun
import random

HEIGHT=500
WIDTH=500
TITLE="Shoot the Alien"

message=""
score=0

alien=Actor("alien")

def place_alien():
    alien.x=random.randint(50,WIDTH-50)
    alien.y=random.randint(50,HEIGHT-50)

def draw():
    screen.fill("red")
    alien.draw()
    screen.draw.text(message,center=(400,100),fontsize=30)
    screen.draw.text("Score:"+str(score),center=(200,100), fontsize=30)

def update():
    pass

def on_mouse_down(pos):
    global message
    global score
    if alien.collidepoint(pos):
        place_alien()
        message="Good shot"
        score+=1
    else:
        message="Missed shot"
        score-=1
place_alien()
pgzrun.go()