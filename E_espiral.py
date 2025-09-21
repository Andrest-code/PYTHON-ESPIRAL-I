import turtle

turtle.speed(100)
turtle.bgcolor('black')
r, g, b = 225, 0, 0

turtle.colormode(255)

for i in range(225 * 2):
    if i < (225 * 1) // 3:
        g += 3
    elif i < (225 * 2) // 3:
        r -= 3
    elif i < (225 * 3) // 3:
        b += 3
    elif i < (225 * 4) // 3:
        g -= 3
    elif i < (225 * 5) // 3:
        r += 3

    turtle.forward(50 + i)
    turtle.right(91)
    turtle.pencolor(r, g, b)

turtle.done()
