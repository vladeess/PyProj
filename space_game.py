import pygame,controls
from gun import Gun
from pygame.sprite import Group
from statistic import Stats
from score import Scores
purple=(104,58,183)





def run():
    pygame.init()

    screen=pygame.display.set_mode((700,800))
    pygame.display.set_caption('Space Game')
    bg_color=(0,0,0)


    gun=Gun(screen)
    bullets=Group()
    inos=Group()
    controls.create_army(screen,inos)
    stats=Stats()
    sc=Scores(screen,stats)

    while True:
        controls.events(screen,gun,bullets)
        if stats.run_game:
            gun.updateGun()
            bullets.update()
            controls.update(bg_color,screen,stats,sc,gun,inos,bullets)
            controls.update_bullets(screen,stats,sc,inos,bullets)
            controls.update_inos(stats,screen,gun,inos,bullets)







run()