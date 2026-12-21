import turtle
import time

delay = 0.1

window = turtle.Screen()
window.title("mikas snake game")
window.bgcolor("OliveDrab2")
window.setup(width = 800, height = 800)
window.tracer(0)

snakehead = turtle.Turtle()
snakehead.speed(0)
snakehead.shape("square")
snakehead.color("DeepSkyBlue2")
snakehead.penup()
snakehead.goto(0,0)
snakehead.direction = "stop"

def go_up():
      snakehead.direction = "up"

def go_down():
      snakehead.direction = "down"

def go_left():
      snakehead.direction = "left"

def go_right():
      snakehead.direction = "right"





def move():
    if snakehead.direction == "up":
        y = snakehead.ycor()
        snakehead.sety(y + 20)

    if snakehead.direction == "down":
        y = snakehead.ycor()
        snakehead.sety(y - 20)

    if snakehead.direction == "left":
        x = snakehead.xcor()
        snakehead.setx(x - 20)

    if snakehead.direction == "right":
        x = snakehead.xcor()
        snakehead.setx(x + 20)


window.listen()
window.onkeypress(go_up, "w")
window.onkeypress(go_down, "s")
window.onkeypress(go_left, "a")
window.onkeypress(go_right, "d")

while True:
    window.update()

    move()

    time.sleep(delay)








window.mainloop()