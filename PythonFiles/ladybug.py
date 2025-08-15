#   a116_buggy_image.py
import turtle as trtl
# instead of a descriptive name of the turtle such as painter,
# a less useful variable name x is used
spider = trtl.Turtle()
spider.pensize(40)
spider.circle(20)
legs = 4
legs_distance = 70
angle = 130 / legs
second_angle = -130 / legs
#Used for pensize
spider.pensize(5)
current_legs = 0
#Current Legs is how many legs have been made while legs is how many have to be made
while (current_legs < 4):
 spider.penup() 
 spider.goto(0,20)
 spider.pendown()
 spider.setheading(angle*current_legs + 100)
 spider.circle(legs_distance, 100)
 current_legs = current_legs + 1
while (current_legs < 8):
 spider.penup()
 spider.goto(0,20)
 spider.pendown()
 spider.setheading(second_angle*current_legs + 200)
 spider.circle(-legs_distance, 100)
 current_legs = current_legs + 1
# Code for head
while(current_legs == 8):
   spider.penup()
   spider.goto(0,-10)
   spider.pendown()
   spider.setheading(180)
   spider.pensize(30)
   spider.circle(10)
  
   current_legs = current_legs + 1
 
 
 
#Code for eyes
if(current_legs == 9):
  spider.goto(-9, -25)
  spider.pencolor('red')
  spider.pensize(4)
  spider.circle(2)
if(current_legs == 9):
 spider.penup()
 spider.goto(9, -25)
 spider.pendown()
 spider.pencolor('red')
 spider.pensize(4)
 spider.circle(2)
#Hides Turtle
spider.hideturtle()
wn = trtl.Screen()
wn.mainloop()
