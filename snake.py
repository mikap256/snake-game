import random
import time
import turtle

score = 0
highscore = 0
segments = []

MODES = {
    "easy": {"delay": 0.13, "min_delay": 0.07, "step": 0.003},
    "medium": {"delay": 0.10, "min_delay": 0.05, "step": 0.005},
    "hard": {"delay": 0.07, "min_delay": 0.03, "step": 0.006},
}

try:
    with open("highscore.txt", "r") as file:
        highscore = int(file.read().strip())
except (FileNotFoundError, ValueError):
    highscore = 0

mode_map = {"1": "easy", "2": "medium", "3": "hard"}
valid = input(
    "Difficulties (if no valid input is entered you will play medium):\n"
    "1 = easy, 2 = medium, 3 = hard: "
).strip()
current_mode = mode_map.get(valid, "medium")
delay = MODES[current_mode]["delay"]

ready = input("start? (yes/no): ").strip().lower()
on = ready == "yes"

if on:
    window = turtle.Screen()
    window.title("mikas snake game")
    window.bgcolor("OliveDrab2")
    window.setup(width=800, height=800)
    # window.register_shape("snake_head", ((12, 0), (-10, 10), (-4, 0), (-10, -10)))
    window.tracer(0)

    snakehead = turtle.Turtle()
    snakehead.speed(0)
    snakehead.shape("square")
    # snakehead.shape("snake_head")
    snakehead.color("DeepSkyBlue2")
    snakehead.penup()
    snakehead.goto(0, 0)
    snakehead.direction = "stop"

    apple = turtle.Turtle()
    apple.speed(0)
    apple.shape("circle")
    apple.color("crimson")
    apple.penup()
    apple.goto(0, 100)

    hud = turtle.Turtle()
    hud.speed(0)
    hud.color("white")
    hud.penup()
    hud.hideturtle()

    def update_hud():
        hud.clear()
        hud.goto(0, 355)
        hud.write(
            f"Score: {score}   High Score: {highscore}   Mode: {current_mode.upper()}",
            align="center",
            font=("Courier", 16, "bold"),
        )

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
            snakehead.sety(snakehead.ycor() + 20)

        if snakehead.direction == "down":
            snakehead.sety(snakehead.ycor() - 20)

        if snakehead.direction == "left":
            snakehead.setx(snakehead.xcor() - 20)

        if snakehead.direction == "right":
            snakehead.setx(snakehead.xcor() + 20)


    def reset_game():
        global score, delay
        time.sleep(1)
        if score > highscore:
            highscore = score
            with open("highscore.txt", "w") as file:
                file.write(str(highscore))
        score = 0
        snakehead.goto(0, 0)
        snakehead.direction = "stop"
        apple.goto(0, 100)

        for segment in segments:
            segment.goto(1000, 1000)
        segments.clear()
        delay = MODES[current_mode]["delay"]
        update_hud()

    window.listen()
    window.onkeypress(go_up, "w")
    window.onkeypress(go_down, "s")
    window.onkeypress(go_left, "a")
    window.onkeypress(go_right, "d")

    update_hud()

    try:
        while True:
            window.update()

            if (
                snakehead.xcor() > 390
                or snakehead.xcor() < -390
                or snakehead.ycor() > 390
                or snakehead.ycor() < -390
            ):
                reset_game()

            if snakehead.distance(apple) < 20:
                applexcor = random.randrange(-380, 400, 20)
                appleycor = random.randrange(-380, 400, 20)
                apple.goto(applexcor, appleycor)

                min_delay = MODES[current_mode]["min_delay"]
                steps = MODES[current_mode]["step"]
                delay = max(min_delay, delay - steps)

                score += 10
                if score > highscore:
                    highscore = score
                    with open("highscore.txt", "w") as file:
                        file.write(str(highscore))
                update_hud()

                new_segment = turtle.Turtle()
                new_segment.speed(0)
                new_segment.shape("square")
                new_segment.color("DeepSkyBlue4")
                new_segment.penup()
                segments.append(new_segment)

            for i in range(len(segments) - 1, 0, -1):
                segments[i].goto(segments[i - 1].xcor(), segments[i - 1].ycor())

            if len(segments) > 0:
                segments[0].goto(snakehead.xcor(), snakehead.ycor())

            move()

            for segment in segments:
                if segment.distance(snakehead) < 20:
                    reset_game()
                    break

            time.sleep(delay)
    except turtle.Terminator:
        pass
