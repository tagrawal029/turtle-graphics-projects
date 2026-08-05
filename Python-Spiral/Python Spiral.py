import turtle
import math
import random

tanush = turtle.Turtle()
tanush.speed(10)
tanush.color("red", "yellow")
tanush.begin_fill()
for i in range(2000):

    tanush.forward(math.sqrt(i))
    tanush.left(i%180)

tanush.end_fill()
turtle.done()

tanush.left(math.sin(i/10)*25)



