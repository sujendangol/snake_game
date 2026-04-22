#Simple Snake game built with the standard turtle module.

import random
import time
import turtle


# Screen setup
WINDOW_SIZE = 600
STEP = 20
START_SPEED = 0.1

wn = turtle.Screen()
wn.title("Snake Game @sujendangol")
wn.bgcolor("#3e2723")
wn.setup(width=WINDOW_SIZE, height=WINDOW_SIZE)
wn.tracer(0)


# Snake head
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("#c5e1a5")
head.penup()
head.goto(0, 0)
head.direction = "stop"


# Food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("#ffcc80")
food.penup()
food.goto(0, 100)


# Pen for score text
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)


segments = []
score = 0
high_score = 0
delay = START_SPEED
game_over = False


def update_score() -> None:
	pen.clear()
	pen.write(
		f"Score: {score}   High Score: {high_score}   (R: restart, Q: quit)",
		align="center",
		font=("Arial", 14, "bold"),
	)


def move() -> None:
	if head.direction == "up":
		head.sety(head.ycor() + STEP)
	elif head.direction == "down":
		head.sety(head.ycor() - STEP)
	elif head.direction == "left":
		head.setx(head.xcor() - STEP)
	elif head.direction == "right":
		head.setx(head.xcor() + STEP)


def go_up() -> None:
	if head.direction != "down":
		head.direction = "up"


def go_down() -> None:
	if head.direction != "up":
		head.direction = "down"


def go_left() -> None:
	if head.direction != "right":
		head.direction = "left"


def go_right() -> None:
	if head.direction != "left":
		head.direction = "right"


def reset_game() -> None:
	global score, delay, game_over

	head.goto(0, 0)
	head.direction = "stop"
	food.goto(0, 100)

	for segment in segments:
		segment.goto(1000, 1000)
	segments.clear()

	score = 0
	delay = START_SPEED
	game_over = False
	update_score()


def stop_game() -> None:
	global game_over
	game_over = True
	head.direction = "stop"


update_score()

wn.listen()
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")
wn.onkeypress(reset_game, "r")
wn.onkeypress(reset_game, "R")
wn.onkeypress(wn.bye, "q")
wn.onkeypress(wn.bye, "Q")


try:
	while True:
		wn.update()

		if game_over:
			time.sleep(delay)
			continue

		half_window = (WINDOW_SIZE // 2) - 10
		if (
			head.xcor() > half_window
			or head.xcor() < -half_window
			or head.ycor() > half_window
			or head.ycor() < -half_window
		):
			stop_game()
			continue

		if head.distance(food) < 20:
			x = random.randint(-14, 14) * STEP
			y = random.randint(-14, 14) * STEP
			food.goto(x, y)

			new_segment = turtle.Turtle()
			new_segment.speed(0)
			new_segment.shape("square")
			new_segment.color("#81d4fa")
			new_segment.penup()
			segments.append(new_segment)

			score += 10
			if score > high_score:
				high_score = score
			delay = max(0.04, delay - 0.002)
			update_score()

		for index in range(len(segments) - 1, 0, -1):
			x = segments[index - 1].xcor()
			y = segments[index - 1].ycor()
			segments[index].goto(x, y)

		if segments:
			segments[0].goto(head.xcor(), head.ycor())

		move()

		for segment in segments:
			if segment.distance(head) < 15:
				stop_game()
				break

		time.sleep(delay)
except turtle.Terminator:
	# Raised when the window is closed; exit quietly.
	pass