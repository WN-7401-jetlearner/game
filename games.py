import pygame
import random
TITLE="catch the flower"
WIDTH=600
HEIGHT=500
flower=Actor("flower")#
message=""
def draw():
    screen.fill(" blue")
    flower.draw()
    screen.draw.text(message,(400,250))
  
def place():
   flower.x=random.randint(0,WIDTH)
   flower.y=random.randint(0,HEIGHT)

def on_mouse_down(pos):
  #print("Hello World")
  global message
  message="click the mouse"
  
  if flower.collidepoint(pos):
     message="Well done"
     place()
  else:
     message="Good attempt"
   