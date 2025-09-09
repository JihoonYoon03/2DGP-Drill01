import random
import turtle

turtle.shape('turtle')
while (True):
    turtle.setheading(random.randint(-30,30))
    turtle.forward(random.randint(100,120))
    turtle.stamp()