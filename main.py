
import turtle
import time
import random

# -------------------------------
# 1. CREATE GAME SCREEN
# -------------------------------

screen = turtle.Screen()
screen.title("🐍 Snake Game")
screen.bgcolor("black")
screen.setup(width=600, height=600)
screen.tracer(0)

# -------------------------------
# 2. DRAW BORDER
# -------------------------------

border = turtle.Turtle()
border.speed(0)
border.color("white")
border.penup()
border.goto(-280, 280)
border.pendown()

for i in range(4):
    border.forward(560)
    border.right(90)

border.hideturtle()

# -------------------------------
# 3. CREATE SNAKE HEAD
# -------------------------------

head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("green")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# -------------------------------
# 4. CREATE FOOD
# -------------------------------

food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()

food.goto(0, 100)

# -------------------------------
# 5. SNAKE BODY
# -------------------------------

body = []

# -------------------------------
# 6. SCORE
# -------------------------------

score = 0

pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 250)

pen.write(
    "Score: 0",
    align="center",
    font=("Arial", 20, "normal")
)

# -------------------------------
# 7. MOVEMENT FUNCTIONS
# -------------------------------

def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

# -------------------------------
# 8. MOVE SNAKE
# -------------------------------

def move():

    if head.direction == "up":
        head.sety(head.ycor() + 20)

    if head.direction == "down":
        head.sety(head.ycor() - 20)

    if head.direction == "left":
        head.setx(head.xcor() - 20)

    if head.direction == "right":
        head.setx(head.xcor() + 20)

# -------------------------------
# 9. KEYBOARD CONTROLS
# -------------------------------

screen.listen()

# Arrow keys
screen.onkeypress(go_up, "Up")
screen.onkeypress(go_down, "Down")
screen.onkeypress(go_left, "Left")
screen.onkeypress(go_right, "Right")

# WASD keys
screen.onkeypress(go_up, "w")
screen.onkeypress(go_down, "s")
screen.onkeypress(go_left, "a")
screen.onkeypress(go_right, "d")

screen.onkeypress(go_up, "W")
screen.onkeypress(go_down, "S")
screen.onkeypress(go_left, "A")
screen.onkeypress(go_right, "D")

# -------------------------------
# 10. MAIN GAME LOOP
# -------------------------------

game_over = False

while not game_over:

    screen.update()

    # Check wall collision
    if (head.xcor() > 270 or head.xcor() < -270 or
        head.ycor() > 270 or head.ycor() < -270):

        game_over = True
        break

    # Check food collision
    if head.distance(food) < 20:

        x = random.randint(-13, 13) * 20
        y = random.randint(-13, 13) * 20

        food.goto(x, y)

        # Create new body part
        new_part = turtle.Turtle()
        new_part.speed(0)
        new_part.shape("square")
        new_part.color("lightgreen")
        new_part.penup()

        body.append(new_part)

        # Increase score
        score += 10

        pen.clear()
        pen.write(
            "Score: " + str(score),
            align="center",
            font=("Arial", 20, "normal")
        )

    # Move snake body
    for i in range(len(body) - 1, 0, -1):

        x = body[i - 1].xcor()
        y = body[i - 1].ycor()

        body[i].goto(x, y)

    # Move first body part
    if len(body) > 0:
        body[0].goto(head.xcor(), head.ycor())

    # Move snake head
    move()

    # Check body collision
    for part in body:

        if part.distance(head) < 10:
            game_over = True
            break

    time.sleep(0.1)

# -------------------------------
# 11. GAME OVER SCREEN
# -------------------------------

screen.clear()
screen.bgcolor("black")

pen = turtle.Turtle()
pen.color("red")
pen.hideturtle()

pen.write(
    "GAME OVER!",
    align="center",
    font=("Arial", 25, "bold")
)

pen.goto(0, -40)

pen.write(
    "Final Score: " + str(score),
    align="center",
    font=("Arial", 18, "normal")
)

screen.mainloop()
