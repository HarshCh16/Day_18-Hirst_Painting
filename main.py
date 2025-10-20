import random
from colorgram import extract
from turtle import Turtle , Screen

timmy = Turtle()
timmy.shape("turtle")

screen = Screen()
screen.colormode(255)

timmy.speed(0)

# rgb = []
# colors = extract('image.jpg' , 20)
# for col in colors:
#     r = col.rgb.r
#     g = col.rgb.g
#     b= col.rgb.b
#     new_color = (r , g , b)
#     rgb.append(new_color)
# print(rgb)

color = [(23, 234, 231), (234, 29, 232), (236, 35, 108), (221, 231, 27), (145, 28, 66), (230, 237, 132), (239, 75, 35), (7, 148, 95), (220, 171, 45), (183, 158, 47), (45, 191, 232), (28, 127, 194), (254, 223, 0), (125, 192, 78), (85, 27, 91), (243, 218, 56), (178, 40, 98), (44, 170, 114), (211, 132, 166), (206, 57, 35)]

timmy.hideturtle()

timmy.penup()
timmy.setheading(225)
timmy.fd(300)
timmy.setheading(0)
timmy.pendown()
timmy.dot(20 , random.choice(color))

for i in range(10):
    for j in range(9):
        timmy.penup()
        timmy.fd(50)
        timmy.pendown()
        timmy.dot(20 , random.choice(color))
    if i % 2 == 0:
        timmy.penup()
        timmy.left(90)
        timmy.forward(50)
        timmy.left(90)
        timmy.pendown()
        if not i == 9 and j == 8:
            timmy.dot(20 , random.choice(color))
    elif i % 2 == 1:
        timmy.penup()
        timmy.right(90)
        timmy.forward(50)
        timmy.right(90)
        timmy.pendown()
        if  not i == 9 and j == 8:
            timmy.dot(20 , random.choice(color))

    



screen.exitonclick()