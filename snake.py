import turtle
import time
import random

delay = 0.1

window = turtle.Screen()
window.title("mikas snake game")
window.bgcolor("OliveDrab2")
window.setup(width = 800, height = 800)
#window.register_shape("snake_head", ((12, 0), (-10, 10), (-4, 0), (-10, -10)))
window.tracer(0)

snakehead = turtle.Turtle()
snakehead.speed(0)
snakehead.shape("square")
#snakehead.shape("snake_head")
snakehead.color("DeepSkyBlue2")
snakehead.penup()
snakehead.goto(0,0)
snakehead.direction = "stop"

apple = turtle.Turtle()
apple.speed(0)
apple.shape("circle")
apple.color("crimson")
apple.penup()
apple.goto(0,100)

segments = []



def go_up():
      if snakehead.direction != "down":
             snakehead.direction = "up"

def go_down():
       if snakehead.direction != "up":
            snakehead.direction = "down"

def go_left():
       if snakehead.direction != "right":
            snakehead.direction = "left"
def go_right():
       if snakehead.direction != "left":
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

    if snakehead.xcor() > 390 or snakehead.xcor() < -390 or snakehead.ycor() > 390 or snakehead.ycor() < -390:
         time.sleep(1)
         snakehead.goto(0, 0)
         snakehead.direction= "stop"
         for segment in segments:
              segment.goto(1000, 1000)
         segments.clear()
         delay = 0.1

        










    if snakehead.distance(apple) < 20:
         applexcor = random.randint(-390, 390)
         appleycor = random.randint(-390, 390)
         apple.goto(applexcor, appleycor)
         delay = max(0.05, delay - 0.005)


         new_segment = turtle.Turtle()
         new_segment.speed(0)
         new_segment.shape("square")
         new_segment.color("DeepSkyBlue4")
         new_segment.penup()
         segments.append(new_segment)

    for i in range(len(segments) -1, 0, -1):
         x = segments[i - 1].xcor()
         y = segments[i - 1].ycor()
         segments[i].goto(x, y)

    if len(segments) > 0:
         x = snakehead.xcor()
         y = snakehead.ycor()
         segments[0].goto(x, y)

    move()

    for segment in segments:
         if segment.distance(snakehead) < 20:
              time.sleep(1)
              snakehead.direction = "stop"
              snakehead.goto(0, 0)

              for segment in segments:
                 segment.goto(1000, 1000)
              segments.clear()
              delay = 0.1
                        
              



    time.sleep(delay)








window.mainloop()