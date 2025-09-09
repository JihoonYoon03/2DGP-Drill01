import turtle

turtle.shape('turtle')

def draw_circle(x, y, r):
    turtle.penup()
    turtle.goto(x, y)
    turtle.stamp()
    turtle.write(f'x:{x}, y:{y}, rad:{abs(r/2)}')
    turtle.penup()
    turtle.goto(x,y - r)
    turtle.pendown()
    turtle.circle(r)

draw_circle(-150, 120, 100)
draw_circle(100, 80, 70)
draw_circle(-100, -180, -50)

turtle.exitonclick()