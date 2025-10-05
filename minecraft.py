from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app=Ursina()
grass_texture=load_texture('assets/grass_block.png')
stone_texture=load_texture('assets/stone_block.png')
brick_texture=load_texture('assets/brick_block.png')
dirt_texture=load_texture('assets/dirt_block.png')

sky_texture=load_texture('assets/skybox.png')
arm_texture=load_texture('assets/arm_texture.png')
punch_sound=Audio('assets/punch_sound.wav',loop=False,autoplay=False)

block_pick=1

class Block(Button):
    def __init__(self,position,texture):
        super().__init__(
            parent=scene,
            position=position,
            model='assets/block',
            origin_y=0.5,
            texture=texture,
            scale=0.5,
            color=color.color(0,0,random.uniform(0.9,1))
        )
    def input(self,key):
        if self.hovered:
            if key=='right mouse down':
                punch_sound.play()
                if block_pick==1:
                    block=Block(self.position+mouse.normal,texture=grass_texture)
                if block_pick==2:
                    block=Block(self.position+mouse.normal,texture=stone_texture)
                if block_pick==3:
                    block=Block(self.position+mouse.normal,texture=brick_texture)
                if block_pick == 4:
                    block = Block(self.position + mouse.normal, texture=dirt_texture)
            if key=='left mouse down':
                punch_sound.play()
                destroy(self)

class Sky(Entity):
    def __init__(self):
        super().__init__(
            parent=scene,
            model='sphere',
            texture=sky_texture,
            scale=150,
            double_sided = True
        )
class Hand(Entity):
    def __init__(self):
        super().__init__(
            parent=camera.ui,
            model='assets/arm',
            texture=arm_texture,
            scale=0.2,
            position=Vec2(0.4,-0.6),
            rotation=Vec3(150,-10,0)

        )
    def active(self):
        self.position=Vec2(0.3,-0.5)
    def passive(self):
        self.position=Vec2(0.4,-0.6)
def update():
    global block_pick
    if held_keys['left mouse'] or held_keys['right mouse']:
        hand.active()
    else:
        hand.passive()
    if held_keys['1']:
        block_pick=1
    if held_keys['2']:
        block_pick=2
    if held_keys['3']:
        block_pick=3
    if held_keys['4']:
        block_pick=4
for x in range(0,50):
    for y in range(0,50):
        block=Block(position=(x,0,y),texture=grass_texture)
for x in range(0,10):
    block=Block(position=(10+x,1,10),texture=brick_texture)
    if x!=1 and x!=2 and x!=3 and x!=4 and x!=5 and x!=6 and x!=7 and x!=8:
        block = Block(position=(10 + x, 2, 10), texture=brick_texture)
    if x != 1 and x != 2 and x != 3 and x != 4 and x != 5 and x != 6 and x != 7 and x != 8:
        block = Block(position=(10 + x, 3, 10), texture=brick_texture)
    block = Block(position=(10 + x, 4, 10), texture=brick_texture)



player=FirstPersonController()
sky=Sky()
hand=Hand()

app.run()
