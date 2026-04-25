import turtle
import time

# =========================
# CLASSE BASE
# =========================
class Box(turtle.Turtle):
    def __init__(self, x, y, w, h):
        super().__init__()

        self.shape("square")
        self.color("white")
        self.penup()
        self.goto(x, y)
        self.shapesize(w, h)

    def up(self):
        self.sety(self.ycor() + (self.ycor() < 220) * 40)

    def down(self):
        self.sety(self.ycor() - (self.ycor() > -220) * 40)

    def draw(self):
        self.write(f"{self.pts}           {self.ptshm2}",
                   font=("Arial", 40, "normal"),
                   align="center")


# =========================
# PLACAR
# =========================
class Score(Box):
    def __init__(self, x, y, w, h):
        super().__init__(x, y, w, h)

        self.goto(x, y)
        self.pts = 0
        self.ptshm2 = 0
        self.hideturtle()
        self.draw()


# =========================
# BOLA
# =========================
class Bal(Box):
    def __init__(self, x, y, w, h):
        super().__init__(x, y, w, h)

        self.bx = 0
        self.by = 0
        self.vx = 8
        self.vy = 8

    def update(self):
        self.bx += self.vx
        self.by += self.vy

        self.goto(self.bx, self.by)

        # colisão player 1
        if self.bx <= hm.xcor() + 30 and hm.ycor() - 100 < self.by < hm.ycor() + 100:
            self.vx *= -1
            

        # colisão player 2
        if self.bx >= hm2.xcor() - 30 and hm2.ycor() - 100 < self.by < hm2.ycor() + 100:
            self.vx *= -1

        # ponto player 1
        if self.bx > hm2.xcor():
            self.reset_ball()
            score.pts += 1
            score.clear()
            score.draw()

        # ponto player 2
        if self.bx < hm.xcor():
            self.reset_ball()
            score.ptshm2 += 1
            score.clear()
            score.draw()

        # colisão teto/chão
        if self.by >= 280 or self.by <= -280:
            self.vy *= -1

    def reset_ball(self):
        self.bx = 0
        self.by = 0
        self.goto(0, 0)
        self.vx *= -1


# =========================
# OBJETOS
# =========================
hm = Box(-350, 0, 8, 1)
hm.color("blue")  # player 1 azul

hm2 = Box(350, 0, 8, 1)
hm2.color("red")  # player 2 vermelho

ball = Bal(0, 0, 1, 1)
score = Score(0, 230, 10, 10)


# =========================
# TELA
# =========================
win = turtle.Screen()
win.title("Pong Python")
win.bgcolor("black")
win.setup(width=800, height=600)
win.tracer(0)


# =========================
# CONTROLES
# =========================
win.listen()
win.onkeypress(hm.up, "w")
win.onkeypress(hm.down, "s")
win.onkeypress(hm2.up, "Up")
win.onkeypress(hm2.down, "Down")


# =========================
# TIMER (5 SEGUNDOS)
# =========================
pen_timer = turtle.Turtle()
pen_timer.hideturtle()
pen_timer.color("white")
pen_timer.penup()
pen_timer.goto(0, 0)

for i in range(5, 0, -1):
    pen_timer.clear()
    pen_timer.write(f"Começando em {i}...", align="center", font=("Arial", 24, "normal"))
    win.update()
    time.sleep(1)

pen_timer.clear()
pen_timer.write("GO!", align="center", font=("Arial", 24, "normal"))
win.update()
time.sleep(1)
pen_timer.clear()


# =========================
# LOOP PRINCIPAL
# =========================
while True:
    win.update()
    ball.update()
    time.sleep(0.01)

win.mainloop()