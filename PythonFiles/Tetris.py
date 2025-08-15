#Tetris
'''
import turtle as trtl
import time

block = trtl.Turtle()
block.setheading(270)
block.penup()

def Block_Drop():
    block.forward(50)
    time.sleep(1)

while True:
    Block_Drop()
    


wn = trtl.Screen()
wn.mainloop()

'''

#MOVING LEFT AND RIGHT 
import turtle as trtl
wn = trtl.Screen()


block = trtl.Turtle()
block.setheading(270)
block.penup()

def Move_Left():
    block.goto(-50,block.ycor())

def Move_Right():
    block.goto(50,block.ycor())

wn.onkeypress(Move_Left, 'a')
wn.onkeypress(Move_Right,'d')

wn.listen()
wn.mainloop()

'''
key_event_handlers = { \
    ('UP',): move_up, \
    ('DOWN',): move_down, \
    ('LEFT',): move_left, \
    ('RIGHT',): move_right, \
    ('RIGHT', 'UP'): move_up_right, \
    ('DOWN', 'RIGHT'): move_down_right, \
    ('LEFT', 'UP'): move_up_left, \
    ('DOWN', 'LEFT'): move_down_left, \
}
'''