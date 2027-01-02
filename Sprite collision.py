import pygame
import random
pygame.init()
width,height=500,400
speed=5
screen=pygame.display.set_mode((width,height))
pygame.display.set_caption("sprite collision")

bg=pygame.transform.scale(
    pygame.image.load("BG.jpg"),(width,height)
)
font=pygame.font.SysFont("times new roman",72)
clock=pygame.time.Clock()

class Sprite(pygame.sprite.Sprite):
    def __init__(self,color):
        super().__init__()
        self.image=pygame.Surface((30,20))
        self.image.fill(color)
        self.rect=self.image.get_rect()
        self.rect.x=random.randint(0,width-30)
        self.rect.y=random.randint(0,height-20)

    def move(self,dx,dy):
        self.rect.x=max(0,min(self.rect.x+dx,width-30))
        self.rect.y=max(0,min(self.rect.y+dy,width-20))

player=Sprite("black")
target=Sprite("red")

sprites = pygame.sprite.Group(player,target)

running=True
won=False
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False

        if event.type==pygame.KEYDOWN and event.key==pygame.K_x:
            running=False

    if not won:
        keys=pygame.key.get_pressed()
        dx=(keys[pygame.K_RIGHT]-keys[pygame.K_LEFT])*speed
        dy=(keys[pygame.K_DOWN]-keys[pygame.K_UP])*speed

        player.move(dx,dy)
        if pygame.sprite.collide_rect(player,target):
            target.kill()
            won=True

    screen.blit(bg,(0,0))
    sprites.draw(screen)
    if won:
            text=font.render("you win",True,"black")
            screen.blit(text, text.get_rect(center=(width//2, height//2)))

    pygame.display.flip()
    clock.tick(90)
pygame.quit()