import pygame
pygame.init()
width_screen=500
height_screen=500
win=pygame.display.set_mode((width_screen,height_screen))
pygame.display.set_caption('TrampGame')

bg=pygame.image.load('pygame_bg.jpg')
player=pygame.image.load('pygame_idle.png')
goLeft=[pygame.image.load('pygame_left_1.png'),
        pygame.image.load('pygame_left_2.png'),
        pygame.image.load('pygame_left_3.png'),
        pygame.image.load('pygame_left_4.png'),
        pygame.image.load('pygame_left_5.png'),
        pygame.image.load('pygame_left_6.png'),]
goRight=[pygame.image.load('pygame_right_1.png'),
        pygame.image.load('pygame_right_2.png'),
        pygame.image.load('pygame_right_3.png'),
        pygame.image.load('pygame_right_4.png'),
        pygame.image.load('pygame_right_5.png'),
        pygame.image.load('pygame_right_6.png'),]
clock=pygame.time.Clock()
left=False
right=False
x=50
y=425
width=40
height=60
speed=5



jump=False
jumpCount=10
animCount=0

run=True
lastMove='right'
def drawGame():
    global animCount
    win.blit(bg,(0,0))
    if animCount>=29:
        animCount=0
    if left==True:
        win.blit(goLeft[animCount//5],(x,y))
        animCount+=1
    elif right==True:
        win.blit(goRight[animCount//5],(x,y))
    else:
        win.blit(player,(x,y))

    pygame.display.update()

while run:
    pygame.time.delay(50)
    events=pygame.event.get()
    for event in events:
        if event.type==pygame.QUIT:
            run=False
    keys=pygame.key.get_pressed()

    if keys[pygame.K_RIGHT] and x<width_screen-width:
        x+=speed
        right=True
        left=False
    elif keys[pygame.K_LEFT] and x>0:
        x-=speed
        left=True
        right=False
    else:
        left=False
        right=False

    if not jump:
        if keys[pygame.K_SPACE]:
            jump=True
    else:
        if jumpCount>=-10:
            if jumpCount<0:
                y+=(jumpCount**2)/2
            else:
                y-=(jumpCount**2)/2
            jumpCount-=1
        else:
            jump=False
            jumpCount=10
    drawGame()
pygame.quit()
