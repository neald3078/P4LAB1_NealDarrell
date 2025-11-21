# Darrell Neal
# 20251121
# P4LAB1


import turtle
t = turtle.Turtle()
t.speed(3)

for _ in range(4):
    t.forward(100)
    t.left(90)

t.penup()
t.forward(150)
t.pendown()

count = 0
while count < 3:
    t.forward(100)
    t.left(120)
    count += 1

turtle.done()