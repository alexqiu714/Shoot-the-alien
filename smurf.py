import pgzrun
import random

HEIGHT = 500
WIDTH = 500

a = Actor("papa_smurf-comics_version")
a.x = 250
a.y = 250

Hit = 0
Miss = 0

msg = "click on the smurf"

def draw():
    screen.fill("black")
    a.draw()
    screen.draw.text(msg, (200, 50))
    screen.draw.text("Hits : " + str (Hit), (10,10))
    screen.draw.text("Misses : " + str (Miss), (10,30))

def on_mouse_down(pos):
    global msg, Hit, Miss
    if a.collidepoint(pos):
        a.x = random.randint(0,500)
        a.y = random.randint(0,500)
        msg = "Good shot!"
        Hit += 1
    
    else:
        msg = "Miss"
        Miss += 1

pgzrun.go()