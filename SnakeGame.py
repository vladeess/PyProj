import pygame,random
fps=15
winWidth=640
winHeight=480
cellSize=20
cellWidth=winWidth//cellSize
cellHeight=winHeight//cellSize

white=(255,255,255)
black=(0,0,0)
red=(255,0,0)
green=(0,255,0)
darkGreen=(0,155,0)
darkGray=(40,40,40)
bgColor=black

up='up'
down='down'
left='left'
right='right'
head=0


def stopGame():
    pygame.quit()

def showStartScreen():
    while True:
        win.fill(bgColor)
        gameName=font.render('Snake',True,green)
        gameNameRect=gameName.get_rect()
        gameNameRect.center=(winWidth//2,winHeight//2)
        win.blit(gameName,gameNameRect)

        pressKeyPlay=font.render('Press any key to play..',True,darkGreen)
        pressKeyPlayRect=pressKeyPlay.get_rect()
        pressKeyPlayRect.bottomright=(winWidth-5,winHeight-5)
        win.blit(pressKeyPlay,pressKeyPlayRect)


        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                stopGame()
            elif event.type==pygame.KEYUP:
                return

        pygame.display.update()
        fpsClock.tick(fps)

def drawGrid():
    for x in range(0,winWidth,cellSize):
        pygame.draw.line(win,darkGray,(x,0),(x,winHeight))
    for y in range(0,winHeight,cellSize):
        pygame.draw.line(win,darkGray,(0,y),(winWidth,y))

def getRandomLocApple():
    return {'x':random.randint(0,cellWidth-1),
            'y':random.randint(0,cellHeight-1)}

def drawApple(appleCoord):
    x=appleCoord['x']*cellSize
    y=appleCoord['y']*cellSize
    appleRect=pygame.Rect(x,y,cellSize,cellSize)
    pygame.draw.rect(win,red,appleRect)

def drawZmeika(zmeikaCoords):
    for coord in zmeikaCoords:
        x=coord['x']*cellSize
        y=coord['y']*cellSize
        zmeikaRect=pygame.Rect(x,y,cellSize,cellSize)
        pygame.draw.rect(win,darkGreen,zmeikaRect)
        zmeikaRectIn=pygame.Rect(x+4,y+4,cellSize-8,cellSize-8)
        pygame.draw.rect(win,green,zmeikaRectIn)



def drawScore(score):
    scoreFont=pygame.font.Font('freesansbold.ttf',14)
    scoreText=font.render('Score:'+str(score),True,darkGreen)
    scoreRect=scoreText.get_rect()
    scoreRect.topleft=(winWidth-180,10)
    win.blit(scoreText,scoreRect)

def gameOver():
    overFont=pygame.font.Font('freesansbold.ttf',48)
    game=overFont.render('Game',True,white)
    over=overFont.render('Over',True,white)
    gameRect=game.get_rect()
    overRect=over.get_rect()
    gameRect.midtop=(winWidth//2,10)
    overRect.midtop=(winWidth//2,gameRect.height+20)
    win.blit(game,gameRect)
    win.blit(over,overRect)
    pygame.time.wait(50)
    pygame.display.update()
    while True:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                stopGame()
            elif event.type==pygame.KEYUP:
                return





def runGame():
    startx=random.randint(5,cellWidth-6)
    starty=random.randint(5,cellHeight-6)
    zmeikaCoords=[{'x':startx,'y':starty},
                  {'x':startx-1,'y':starty},
                  {'x':startx-2,'y':starty}]
    direction=right
    appleCoord=getRandomLocApple()
    while True:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                stopGame()
            elif event.type==pygame.KEYDOWN:
                if event.key==pygame.K_LEFT and direction!=right:
                    direction=left
                elif event.key==pygame.K_RIGHT and direction!=left:
                    direction=right
                elif event.key==pygame.K_UP and direction!=down:
                    direction=up
                elif event.key==pygame.K_DOWN and direction!=up:
                    direction=down
                elif event.key==pygame.K_ESCAPE:
                    stopGame()

        if direction==up:
            newHead={'x':zmeikaCoords[head]['x'],'y':zmeikaCoords[head]['y']-1}
        elif direction==down:
            newHead={'x':zmeikaCoords[head]['x'],'y':zmeikaCoords[head]['y']+1}
        elif direction==left:
            newHead = {'x': zmeikaCoords[head]['x']-1, 'y': zmeikaCoords[head]['y']}
        elif direction==right:
            newHead = {'x': zmeikaCoords[head]['x']+1, 'y': zmeikaCoords[head]['y']}
        zmeikaCoords.insert(0,newHead)

        if zmeikaCoords[head]['x']==appleCoord['x'] and zmeikaCoords[head]['y']==appleCoord['y']:
            appleCoord=getRandomLocApple()
        else:
            del zmeikaCoords[-1]

        for coord in zmeikaCoords[1:]:
            if coord['x']==zmeikaCoords[head]['x'] and coord['y']==zmeikaCoords[head]['y']:
                return

        if zmeikaCoords[head]['x']==-1 or zmeikaCoords[head]['x']==cellWidth or zmeikaCoords[head]['y']==-1 or zmeikaCoords[head]['y']==cellHeight:
            return





        win.fill(bgColor)
        drawGrid()
        drawApple(appleCoord)
        drawZmeika(zmeikaCoords)
        drawScore(len(zmeikaCoords)-3)

        pygame.display.update()
        fpsClock.tick((fps))



pygame.init()
fpsClock=pygame.time.Clock()
win=pygame.display.set_mode((winWidth,winHeight))
font=pygame.font.Font('freesansbold.ttf',32)
pygame.display.set_caption('Snake 1.0')
showStartScreen()
while True:
    runGame()


    gameOver()
