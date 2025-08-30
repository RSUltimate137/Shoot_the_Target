import pgzrun
import random

HEIGHT=500
WIDTH=500
TITLE="Shoot the Target"

message=""
score=0

target=Actor("t1")

def place_target():
    target.x=random.randint(50,WIDTH-50)
    target.y=random.randint(50,HEIGHT-50)

def draw():
    screen.fill("black")
    target.draw()
    screen.draw.text(message,center=(400,100),fontsize=30)
    screen.draw.text("Score:"+str(score),center=(200,100), fontsize=30)

def update():
    pass

def on_mouse_down(pos):
    global message
    global score
    if target.collidepoint(pos):
        place_target()
        message="Good shot"
        score+=1
    else:
        message="Missed shot"
        score-=1
place_target()
pgzrun.go()