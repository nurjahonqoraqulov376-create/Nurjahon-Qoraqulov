import turtle
import time
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("8-Mart Tabrik")

t = turtle.Turtle()
t.speed(0)
t.color("red")
t.width(3)

def draw_heart():
    t.begin_fill()
    t.left(140)
    t.forward(180)
    t.circle(-90, 200)
    t.left(120)
    t.circle(-90, 200)
    t.forward(180)
    t.end_fill()

for i in range(36):
    t.circle(10)
    t.right(10)

draw_heart()

text = turtle.Turtle()
text.hideturtle()
text.color("white")
text.penup()
text.goto(-200, -50)

message = "8-mart bayraming bilan xotinjonim ❤️"

x = -200
for letter in message:
    text.goto(x, -50)
    text.write(letter, font=("Arial", 20, "bold"))
    x += 15
    time.sleep(0.1)

heart = turtle.Turtle()
heart.color("pink")
heart.speed(0)
heart.penup()

positions = [(-150,100),(150,100),(-200,0),(200,0),(0,150)]

for pos in positions:
    heart.goto(pos)
    heart.pendown()
    heart.begin_fill()
    heart.left(140)
    heart.forward(30)
    heart.circle(-15,200)
    heart.left(120)
    heart.circle(-15,200)
    heart.forward(30)
    heart.end_fill()
    heart.penup()

turtle.done()