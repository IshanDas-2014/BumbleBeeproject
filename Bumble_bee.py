import pgzrun
from random import randint

WIDTH=600
HEIGHT=500

score=0

bee=Actor("bee")
bee.pos=100,100

flower=Actor("flower")
flower.pos=200,200

def draw():
    screen.blit("background",(0,0))
    flower.draw()
    bee.draw()



def update():
    if keyboard.left:
        bee.x=bee.x-2
    if keyboard.right:
        bee.x=bee.x+2
    
  

pgzrun.go()



