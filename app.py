import random
import time
import turtle

WIDTH, HEIGHT = 600, 600
STEP = 20
DELAY = 0.1


class SnakeGame:
    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.title("Python Snake Game")
        self.screen.bgcolor("#111827")
        self.screen.setup(width=WIDTH, height=HEIGHT)
        self.screen.tracer(0)

        self.pen = turtle.Turtle()
        self.pen.hideturtle()
        self.pen.penup()
        self.pen.color("#F9FAFB")

        self.food = turtle.Turtle()
        self.food.shape("circle")
        self.food.color("#EF4444")
        self.food.penup()

        self.head = turtle.Turtle()
        self.head.shape("square")
        self.head.color("#22C55E")
        self.head.penup()

        self.segments = []
        self.score = 0
        self.high_score = 0
        self.direction = "stop"
        self.game_over = False

        self.bind_keys()
        self.reset_game()

    def bind_keys(self):
        self.screen.listen()
        self.screen.onkey(self.go_up, "Up")
        self.screen.onkey(self.go_down, "Down")
        self.screen.onkey(self.go_left, "Left")
        self.screen.onkey(self.go_right, "Right")
        self.screen.onkey(self.restart, "r")
        self.screen.onkey(self.restart, "R")

    def go_up(self):
        if self.direction != "down" and not self.game_over:
            self.direction = "up"

    def go_down(self):
        if self.direction != "up" and not self.game_over:
            self.direction = "down"

    def go_left(self):
        if self.direction != "right" and not self.game_over:
            self.direction = "left"

    def go_right(self):
        if self.direction != "left" and not self.game_over:
            self.direction = "right"

    def spawn_food(self):
        max_x = (WIDTH // 2) - STEP
        max_y = (HEIGHT // 2) - STEP
        occupied = [(self.head.xcor(), self.head.ycor())] + [
            (seg.xcor(), seg.ycor()) for seg in self.segments
        ]
        while True:
            x = random.randrange(-max_x, max_x + 1, STEP)
            y = random.randrange(-max_y, max_y + 1, STEP)
            if (x, y) not in occupied:
                self.food.goto(x, y)
                break

    def draw_hud(self):
        self.pen.clear()
        self.pen.goto(0, HEIGHT // 2 - 35)
        self.pen.write(
            f"Score: {self.score}   High Score: {self.high_score}",
            align="center",
            font=("Consolas", 16, "bold"),
        )
        if self.game_over:
            self.pen.goto(0, 15)
            self.pen.write(
                "GAME OVER",
                align="center",
                font=("Consolas", 28, "bold"),
            )
            self.pen.goto(0, -20)
            self.pen.write(
                "Press R to play again",
                align="center",
                font=("Consolas", 14, "normal"),
            )

    def reset_game(self):
        for seg in self.segments:
            seg.goto(1000, 1000)
        self.segments.clear()
        self.head.goto(0, 0)
        self.direction = "stop"
        self.score = 0
        self.game_over = False
        self.spawn_food()
        self.draw_hud()
        self.screen.update()

    def restart(self):
        if self.game_over:
            self.reset_game()

    def move_snake(self):
        # Move tail segments in reverse order to the position of the segment ahead
        for idx in range(len(self.segments) - 1, 0, -1):
            x = self.segments[idx - 1].xcor()
            y = self.segments[idx - 1].ycor()
            self.segments[idx].goto(x, y)

        if self.segments:
            self.segments[0].goto(self.head.xcor(), self.head.ycor())

        x, y = self.head.xcor(), self.head.ycor()
        if self.direction == "up":
            self.head.sety(y + STEP)
        elif self.direction == "down":
            self.head.sety(y - STEP)
        elif self.direction == "left":
            self.head.setx(x - STEP)
        elif self.direction == "right":
            self.head.setx(x + STEP)

    def grow_snake(self):
        new_segment = turtle.Turtle()
        new_segment.shape("square")
        new_segment.color("#4ADE80")
        new_segment.penup()
        self.segments.append(new_segment)

    def check_collisions(self):
        limit_x = (WIDTH // 2) - (STEP // 2)
        limit_y = (HEIGHT // 2) - (STEP // 2)
        hx, hy = self.head.xcor(), self.head.ycor()

        # Wall collision
        if abs(hx) >= limit_x or abs(hy) >= limit_y:
            return True

        # Self collision
        for seg in self.segments:
            if seg.distance(self.head) < STEP * 0.5:
                return True

        return False

    def run(self):
        while True:
            if not self.game_over:
                if self.direction != "stop":
                    self.move_snake()

                    # Food collision
                    if self.head.distance(self.food) < STEP * 0.5:
                        self.grow_snake()
                        self.score += 10
                        if self.score > self.high_score:
                            self.high_score = self.score
                        self.spawn_food()
                        self.draw_hud()

                    # Wall or body collision
                    if self.check_collisions():
                        self.game_over = True
                        self.draw_hud()

                self.screen.update()
            time.sleep(DELAY)


if __name__ == "__main__":
    game = SnakeGame()
    game.run()