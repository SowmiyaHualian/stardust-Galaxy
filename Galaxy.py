import turtle
import random
import colorsys
import math

random.seed(7)
TILT = 0.45

screen = turtle.Screen()
screen.setup(780, 482)
screen.bgcolor("#03030b")
screen.colormode(1.0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.penup()

def glow(h, v = 1.0, s = 0.75):
    return colorsys.hsv_to_rgb(h % 1.0, s, v)

def place(x,y):
    y *= 0.55
    c, s = math.cos(TILT), math.sin(TILT)
    t.goto(x * c - y * s, x * s + y * c)

def starts():
    for _ in range(1000):
        x = random.uniform(-385, 385)
        y = random.uniform(-235, 235)
        t.goto(x, y)
        t.dot(random.randint(1, 3), "white") 

def dust():
    for _ in range(700):
        r = random.gauss(0, 120)
        a = random.uniform(0, math.tau)
        place(r * math.cos(a), r * math.sin(a))
        t.dot(random.randint(2, 4), glow(0.7, 0.3))

def arms(count):
    for i in range(count):
        for k in range(4):
            d = i / count
            a = k * math.pi / 2 + d * 5.5
            r = 10 + d * 290
            s = 4 + d * 26
            x = r * math.cos(a) + random.gauss(0, s)
            y = r * math.sin(a) + random.gauss(0, s)
            place(x, y)
            hue = 0.13 - d * 0.55
            v = random.uniform(0.6, 1)
            size = random.randint(2, 4)
            t.dot(size, glow(hue, v))

def core():
    for _ in range(260):
        r = random.gauss(0, 26)
        a = random.uniform(0, math.tau)
        place(r * math.cos(a), r * math.sin(a))
        t.dot(random.randint(2, 5), glow(0.12, 1.0, 0.35))

def sparkle():
    for _ in range(25):
        r = random.gauss(0, 120)
        a = random.uniform(0, math.tau)
        place(r * math.cos(a), r * math.sin(a))
        t.dot(random.randint(3, 5), "white")

starts()
dust()
arms(900)
core()
sparkle()
t.goto(0, 0)
for size, colour in [(30, "#5a3a24"), (24, "#a87444"), (18, "#e8b870"), (12, "#fff3c4")]:
    t.dot(size, colour)
t.dot(26, "#fff3c4")
turtle.done()