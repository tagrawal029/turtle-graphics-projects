import turtle
tanush = turtle.Turtle()
tanush.speed(15)
tanush.getscreen().bgcolor("yellow")
tanush.penup()
tanush.goto((-200, 100))
tanush.pendown()

def star(tanush, size):
    if size <= 10:
        return
    else:
        turtle.begin_fill()
        for i in range(5):
            tanush.forward(size)
            star(tanush, size/3)
            tanush.left(216)
        turtle.end_fill()
star(tanush, 250)


turtle.done()
