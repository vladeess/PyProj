from tkinter import *
import time,random
tk=Tk()
canvas=Canvas(tk,width=500,height=400)
tk.resizable(0,0)
canvas.pack()
tk.title('GameTest')
tk.update()

class Ball:
    def __init__(self,canvas,color,platform):
        self.platform=platform
        self.canvas=canvas
        self.id=canvas.create_oval(10,10,25,25,fill=color)
        self.canvas.move(self.id,245,100)
        start=[-3,-2,-1,1,2,3]
        self.x=random.choice(start)
        self.y=-5

    def hitPlatform(self,posBall):
        posPlatform=self.canvas.coords(self.platform.id)
        if posBall[3]>=posPlatform[1]:
            if posBall[2]>=posPlatform[0] and posBall[0]<=posPlatform[2]:
                return True
        return False

    def draw(self):
        self.canvas.move(self.id,self.x,self.y)
        pos=self.canvas.coords(self.id)
        if pos[0]<=0:
            self.x*=-1
        if pos[1]<=0:
            self.y*=-1
        if pos[2]>=500:
            self.x*=-1
        if pos[3]>=400:
            self.y*=-1

        if self.hitPlatform(pos)==True:
            self.y*=-1




class Platform:
    def __init__(self,canvas,color):
        self.canvas=canvas
        self.id=canvas.create_rectangle(0,0,100,10,fill=color)
        self.canvas.move(self.id,200,350)
        self.x=0
        self.canvas.bind_all('<KeyPress-Left>',self.turnLeft)
        self.canvas.bind_all('<KeyPress-Right>',self.turnRight)

    def turnLeft(self,evt):
        pos=self.canvas.coords(self.id)
        if pos[0]>0:
            self.x=-4

    def turnRight(self,evt):
        pos=self.canvas.coords(self.id)
        if pos[2]<500:
            self.x=4

    def draw(self):
        self.canvas.move(self.id,self.x,0)
        pos=self.canvas.coords(self.id)
        if pos[0]<=0:
            self.x=0
        if pos[2]>=500:
            self.x=0

platform=Platform(canvas,'grey')
ball=Ball(canvas,'red',platform)


while True:
    ball.draw()
    platform.draw()
    tk.update()
    tk.update_idletasks()
    time.sleep(0.01)

