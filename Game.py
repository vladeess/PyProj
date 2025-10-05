import random,time
from tkinter import *
tk=Tk()
canvas=Canvas(tk,width=500,height=400,bg='black')
tk.resizable(0,0)
tk.title=('Arkanoid')
canvas.pack()
tk.update()

def quitgame(evt):
    tk.destroy()
    print('Game has been destroyed')
#quitButton=Button(tk,text='Exit',command=quitgame)
#quitButton.pack()
canvas.bind_all('<KeyPress-Escape>',quitgame)






class Ball():
    def __init__(self,canvas,color,platform,target1,target2,target3,target4,target5,target6,target7,target8):
        self.target1 = target1
        self.target2 = target2
        self.target3 = target3
        self.target4 = target4
        self.target5 = target5
        self.target6 = target6
        self.target7 = target7
        self.target8 = target8
        self.canvas = canvas
        self.platform = platform
        self.id=canvas.create_oval(10,10,25,25,fill=color)
        self.canvas.move(self.id,245,100)
        start=[-3,-2,-1,1,2,3]
        self.x=random.choice(start)
        self.y=-6
        self.life=3
        self.life_id=canvas.create_text(475,375,text=(self.life),font='48',fill='red')
        self.score=0
        self.score_id = canvas.create_text(20, 375, text=self.score, font=('Courier', 15), fill=color)




    def hitPlatform(self,posBall):
        posPlatform=self.canvas.coords(self.platform.id)
        if posBall[3] >= posPlatform[1]:
            self.score+=1
            self.canvas.delete(self.score_id)
            self.score_id = canvas.create_text(20, 375, text=self.score, font=('Courier', 15), fill='green')
        if posBall[3]>=posPlatform[1]:
            if posBall[2]>=posPlatform[0] and posBall[0]<=posPlatform[2]:
                return True
        return False

    def hitTarget1(self,posBall):
        try:
            posTarget1=self.canvas.coords(self.target1.id)
            if posBall[1]<=posTarget1[3]:
                if posBall[2]>=posTarget1[0] and posBall[0]<=posTarget1[2]:
                    if self.target1.hit==0:
                        self.canvas.itemconfig(self.target1.id,fill='brown')
                        self.target1.hit+=1
                    else:
                        self.canvas.delete(self.target1.id)
                    return True
        except:
            pass
        return False

    def hitTarget2(self,posBall):
        try:
            posTarget2=self.canvas.coords(self.target2.id)
            if posBall[1]<=posTarget2[3]:
                if posBall[2]>=posTarget2[0] and posBall[0]<=posTarget2[2]:
                    if self.target2.hit==0:
                        self.canvas.itemconfig(self.target2.id,fill='pink')
                        self.target2.hit+=1
                    else:
                        self.canvas.delete(self.target2.id)
                    return True
        except:
            pass
        return False

    def hitTarget3(self,posBall):
        try:
            posTarget3=self.canvas.coords(self.target3.id)
            if posBall[1]<=posTarget3[3]:
                if posBall[2]>=posTarget3[0] and posBall[0]<=posTarget3[2]:
                    if self.target3.hit==0:
                        self.canvas.itemconfig(self.target3.id,fill='yellow')
                        self.target3.hit+=1
                    else:
                        self.canvas.delete(self.target3.id)
                    return True
        except:
            pass
        return False

    def hitTarget4(self,posBall):
        try:
            posTarget4=self.canvas.coords(self.target4.id)
            if posBall[1]<=posTarget4[3]:
                if posBall[2]>=posTarget4[0] and posBall[0]<=posTarget4[2]:
                    if self.target4.hit==0:
                        self.canvas.itemconfig(self.target4.id,fill='lime')
                        self.target4.hit+=1
                    else:
                        self.canvas.delete(self.target4.id)
                    return True
        except:
            pass
        return False

    def hitTarget5(self,posBall):
        try:
            posTarget5=self.canvas.coords(self.target5.id)
            if posBall[1]<=posTarget5[3]:
                if posBall[2]>=posTarget5[0] and posBall[0]<=posTarget5[2]:
                    if self.target5.hit==0:
                        self.canvas.itemconfig(self.target5.id,fill='darkblue')
                        self.target5.hit+=1
                    else:
                        self.canvas.delete(self.target5.id)
                    return True
        except:
            pass
        return False

    def hitTarget6(self,posBall):
        try:
            posTarget6=self.canvas.coords(self.target6.id)
            if posBall[1]<=posTarget6[3]:
                if posBall[2]>=posTarget6[0] and posBall[0]<=posTarget6[2]:
                    if self.target6.hit==0:
                        self.canvas.itemconfig(self.target6.id,fill='purple')
                        self.target6.hit+=1
                    else:
                        self.canvas.delete(self.target6.id)
                    return True
        except:
            pass
        return False

    def hitTarget7(self,posBall):
        try:
            posTarget7=self.canvas.coords(self.target7.id)
            if posBall[1]<=posTarget7[3]:
                if posBall[2]>=posTarget7[0] and posBall[0]<=posTarget7[2]:
                    if self.target7.hit==0:
                        self.canvas.itemconfig(self.target7.id,fill='red')
                        self.target7.hit+=1
                    else:
                        self.canvas.delete(self.target7.id)
                    return True
        except:
            pass
        return False

    def hitTarget8(self,posBall):
        try:
            posTarget8=self.canvas.coords(self.target8.id)
            if posBall[1]<=posTarget8[3]:
                if posBall[2]>=posTarget8[0] and posBall[0]<=posTarget8[2]:
                    if self.target8.hit==0:
                        self.canvas.itemconfig(self.target8.id,fill='white')
                        self.target8.hit+=1
                    else:
                        self.canvas.delete(self.target8.id)
                    return True
        except:
            pass
        return False

    def draw(self):
        self.canvas.move(self.id,self.x,self.y)
        pos=self.canvas.coords(self.id)
        if pos[1]<=0:
            self.y*=-1
        if pos[3]>=400:
            self.score=0
            self.canvas.delete(self.score_id)
            self.score_id = canvas.create_text(20, 375, text=self.score, font=('Courier', 15), fill='green')
            self.y*=-1
            self.life-=1
            self.canvas.delete(self.life_id)
            self.life_id = canvas.create_text(475,375, text=(self.life), font='48', fill='red')
        if self.life==-1:
            self.canvas.delete(self.life_id)
            self.life_id = canvas.create_text(250, 200, text='GAME OVER', font='48', fill='red')
        if pos[0]<=0:
            self.x*=-1
        if pos[2]>=500:
            self.x*=-1
        if self.hitPlatform(pos)==True:
            self.y*=-1
        if self.hitTarget1(pos)==True:
            self.y*=-1
        if self.hitTarget2(pos)==True:
            self.y*=-1
        if self.hitTarget3(pos)==True:
            self.y*=-1
        if self.hitTarget4(pos)==True:
            self.y*=-1
        if self.hitTarget5(pos)==True:
            self.y*=-1
        if self.hitTarget6(pos)==True:
            self.y*=-1
        if self.hitTarget7(pos)==True:
            self.y*=-1
        if self.hitTarget8(pos)==True:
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
        pos = self.canvas.coords(self.id)
        if pos[0]<=0:
            self.x=0
        if pos[2]>=500:
            self.x=0

class Target:
    def __init__(self,canvas,color,x,y):
        self.canvas=canvas
        self.id=canvas.create_rectangle(0,0,80,10,fill=color)
        self.canvas.move(self.id,x,y)
        self.hit=0

target1=Target(canvas,'lime',36,10)
target2=Target(canvas,'red',152,10)
target3=Target(canvas,'purple',268,10)
target4=Target(canvas,'brown',384,10)
target5=Target(canvas,'yellow',36,30)
target6=Target(canvas,'gray',152,30)
target7=Target(canvas,'blue',268,30)
target8=Target(canvas,'green',384,30)
    #def createWidgets(self):
    #    mainmenu = Menu(tk)
     #   tk.config(menu = mainmenu)

     #   filemenu = Menu(mainmenu,tearoff = 0)
      #  filemenu.add_command(label = 'Open file')
      #  filemenu.add_command(label = 'Save file')

      #  mainmenu.add_cascade(label = 'File',menu = filemenu)
       # mainmenu.add_cascade(label='Setting')





platform=Platform(canvas,'white')
ball=Ball(canvas,'red',platform,target1,target2,target3,target4,target5,target6,target7,target8)

while True:
    ball.draw()
    if ball.life==-1:
        canvas.create_text(250,200,text='GAME OVER',font='48',fill='red')
        canvas.delete(ball.life_id)
        tk.update()
        time.sleep(5)
        tk.destroy()
    platform.draw()
    tk.update_idletasks()
    tk.update()
    time.sleep(0.01)
mainloop()
