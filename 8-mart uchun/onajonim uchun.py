import turtle
import time
import random

screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.color("red")

def heart(size):
    t.begin_fill()
    t.left(140)
    t.forward(size)
    t.circle(-size/2, 200)
    t.left(120)
    t.circle(-size/2, 200)
    t.forward(size)
    t.end_fill()

t.penup()
t.goto(0,-50)
t.pendown()
heart(180)

text = turtle.Turtle()
text.hideturtle()
text.color("white")
text.penup()

def write_text(msg, y):
    text.goto(-250, y)
    for harf in msg:
        text.write(harf, font=("Arial", 26, "bold"))
        text.forward(18)

write_text("Jannatim Onajonim", 60)
time.sleep(0.5)

write_text("Sizni yaxshi ko'raman", 20)
time.sleep(0.5)

write_text("8-Mart bilan tabriklayman", -40)

h = turtle.Turtle()
h.hideturtle()
h.speed(0)
h.color("pink")

def small_heart(x,y):
    h.penup()
    h.goto(x,y)
    h.pendown()
    h.begin_fill()
    h.left(140)
    h.forward(20)
    h.circle(-10,200)
    h.left(120)
    h.circle(-10,200)
    h.forward(20)
    h.end_fill()
    h.setheading(0)

for i in range(20):
    small_heart(random.randint(-350,350), random.randint(-200,200))

turtle.done()