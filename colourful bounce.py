import pygame
import random
pygame.init()
sprite_event=pygame.USEREVENT+1
bg_event=pygame.USEREVENT+2
bg_colors=['blue','lightblue' ,'darkblue']
sprite_colors=['yellow','magenta','orange','white']
class Sprite(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image=pygame.Surface((30,20))
        self.image.fill('white')
        self.rect=self.image.get_rect()
        self.velocity=[1,1]

    def update(self):
        self.rect.move_ip(self.velocity)

        if self.rect.left <=0 or self.rect.right >=500:
            self.velocity[0] *=-1
            pygame.event.post(pygame.event.Event(sprite_event))
            pygame.event.post(pygame.event.Event(bg_event))
        if self.rect.top <=0 or self.rect.bottom >=400:
            self.velocity[1] *=-1
            pygame.event.post(pygame.event.Event(sprite_event))
            pygame.event.post(pygame.event.Event(bg_event))
screen=pygame.display.set_mode((500,400))
pygame.display.set_caption("boundary sprite")
clock=pygame.time.Clock()
sprite=Sprite()
sprite.rect.x=random.randint(0,470)
sprite.rect.y=random.randint(0,380)
sprites=pygame.sprite.Group(sprite)
bg_color='blue'
running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        elif event.type == sprite_event:
            sprite.image.fill(random.choice(sprite_colors))
        elif event.type==bg_event:
            bg_color=random.choice(bg_colors)
    sprites.update()
    screen.fill(bg_color)
    sprites.draw(screen)
    pygame.display.flip()
    clock.tick(240)
pygame.quit()


                
