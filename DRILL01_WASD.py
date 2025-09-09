import turtle

def moveUp():
    turtle.stamp()
    turtle.setheading(90)
    turtle.forward(50)

def moveDown():
    turtle.stamp()
    turtle.setheading(-90)
    turtle.forward(50)

def moveLeft():
    turtle.stamp()
    turtle.setheading(180)
    turtle.forward(50)

def moveRight():
    turtle.stamp()
    turtle.setheading(0)
    turtle.forward(50)

def endTurtle():
    turtle.reset()

turtle.shape('turtle')
turtle.onkey(moveUp, 'w')
turtle.onkey(moveDown, 's')
turtle.onkey(moveLeft, 'a')
turtle.onkey(moveRight, 'd')
turtle.onkey(endTurtle, 'Escape')
turtle.listen()
turtle.mainloop()