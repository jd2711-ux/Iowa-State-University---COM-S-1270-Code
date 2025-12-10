# Jackson McCarty                       9-10-25

# Lab 2                Writing initials with Turtle
# Citation [MH]

from turtle import*
import turtle
screen=turtle.Screen()
screen.bgcolor("green")

turtle.penup()
right(180)
forward(300)
right(90)
forward(250)
turtle.pendown()
turtle.pensize(10)
begin_fill()
color("black", "orange")
right(90)
forward(240)
right(90)
forward(40)
right(90)
forward(100)
right(-90)
forward(240)
right(90)
forward(140)
right(90)
forward(40)
right(90)
forward(100)
right(-90)
forward(200)
right(-90)
forward(100)
right(90)
forward(40)
end_fill()
penup()
right(90)
forward(300)
pendown()
begin_fill()
color("white", "red")
forward(40)
right(45)
forward(240)
right(-90)
forward(230)
right(45)
forward(40)
right(90)
forward(240)
right(90)
forward(40)
right(90)
forward(150)
right(-135)
forward(230)
right(90)
forward(240)
right(-135)
forward(160)
right(90)
forward(40)
right(90)
forward(250)
end_fill()

turtle.exitonclick()
















