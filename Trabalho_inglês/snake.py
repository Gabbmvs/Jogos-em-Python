import turtle
import time
import random
import pygame
pygame.mixer.init()  #prepara o programa para efeitos sonoros 
pygame.mixer.set_num_channels(3) #números de sons/canais para tocar ao mesmo tempo

delay = 0.1

#board
wn = turtle.Screen()
wn.title('Jogo da cobrinha')
wn.bgcolor("green")
wn.setup(width=600, height=600)
wn.tracer(0) 

     
pygame.mixer.music.load("musica.mp3")
pygame.mixer.music.play()

#snake cabeça
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("blue")
head.penup()
head.goto(0,0)
head.direction = "stop"

#Snake food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0,100)

segments = []

#score
score = 0 
high_score = 0


#Pen
pen  = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color('white')
pen.penup()
pen.hideturtle()
pen.goto(0, 240)
pen.write("Score: 0 High Score: 0", align="center", font=("Courier", 24, "normal" ) )

#pen Game Over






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


def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)
    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)
    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)
    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)

#Keyboard bindings

wn.listen()
wn.onkeypress(go_up, "w" )
wn.onkeypress(go_down, "s" )
wn.onkeypress(go_left, "a" )
wn.onkeypress(go_right, "d" )

while True:

    wn.update()
    #checagem de colisão
    if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 290 or head.ycor() < -290:

        pen2  = turtle.Turtle()
        pen2.speed(0)
        pen2.shape("square")
        pen2.color('white')
        pen2.penup()
        pen2.hideturtle()
        pen2.goto(0, 0)
        pen2.write("Game Over 🐍🍎", align="center", font=("KiwiSoda", 32, "normal" ) )
        
        #som de game over
        pygame.mixer.music.load("game_over.mp3")
        pygame.mixer.music.play()
        time.sleep(4)
        head.goto(0, 0)
        head.direction = "stop"
        

        #Hide the segments
        for segment  in segments:
            segment.goto(1000, 1000)

        #Clear the segments list
        segments.clear()
        score = 0
        #reset the delay
        delay = 0.1
        pen.clear()
        pen.write(f'Score: {score} High Score: {high_score}', align="center", font=("Courier", 24, "normal" ) )
   
    if head.distance(food) < 20:
        x = random.randint(-290, 290)
        y = random.randint(-290, 290)
        food.goto(x,y)


        new_segment = turtle.Turtle()

        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("purple")
        new_segment.penup()

        delay -= 0.001

        #adicionar ao score
        
        score  += 10

        #som da maçã        
        som_maça = pygame.mixer.Sound("maça.mp3")
        som_maça.play()

        if score > high_score:
            high_score = score
        pen.clear()
        pen.write(f'Score: {score} High Score: {high_score}', align="center", font=("Courier", 24, "normal" ) )
        
        #new_segment2 = turtle.Turtle()
        #new_segment2.speed(0)
        #new_segment2.shape("square")
        #new_segment2.color("blue")
        #new_segment2.penup()
        
        
        segments.append(new_segment)
        #segments.append(new_segment2)

    for index in range(len(segments)-1, 0, -1):
        x = segments[index - 1].xcor()
        y = segments[index - 1].ycor()
        segments[index].goto(x,y)

    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x,y)

    move()


    time.sleep(delay)
wn.mainloop()