import turtle

screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("white")
t = turtle.Turtle()
t.pensize(3)
t.color("blue")
t.fillcolor("lightblue")
t.speed(3)

def draw_hexagon(t, side_length):
   
    angle = 60
    t.begin_fill()
    for _ in range(6):
        t.forward(side_length)
        t.left(angle)
    t.end_fill()

side_length = 100
draw_hexagon(t, side_length)

t.hideturtle()
turtle.done()