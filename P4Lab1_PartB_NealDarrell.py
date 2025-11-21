# Darrell Neal
# 20251121
# P4LAB1


import turtle

t = turtle.Turtle()
t.speed(3)

t.color("blue")
t.pensize(4)

# Example: D
t.penup()
t.goto(-50, 0)
t.pendown()

t.left(90)
t.forward(100)
t.right(90)
t.circle(-50, 180)
t.right(90)
t.forward(100)

t.penup()
t.goto(100, 0)
t.pendown()

# Example: N
t.left(180)
t.forward(100)
t.right(150)
t.forward(115)
t.left(150)
t.forward(100)

turtle.done()