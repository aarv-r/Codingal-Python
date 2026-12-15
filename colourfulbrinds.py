import pygame,random
pygame.init()
spriteevent=pygame.USEREVENT+1
bgevent=pygame.USEREVENT+2
bgcolours=['blue' , 'lightblue' , 'darkblue']
spritecolours=['yellow' , 'orange' , 'red']
class Sprite(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image=pygame.Surface((30,20))
        self.image.fill('white')
        self.rect=self.image.get_rect()
        self.rect.x=random.randint(0,500)
        self.rect.y=random.randint(0,400)
        self.speed=[2,2]
    def update(self):
        self.rect.move_ip(self.speed)
        if self.rect.left<=0 or self.rect.right >=500:
            self.speed[0]*=-1
            pygame.event.post(pygame.event.Event(spriteevent))
            pygame.event.post(pygame.event.Event(bgevent))
        if self.rect.top<=0 or self.rect.bottom >=400:
            self.speed[1]*=-1
            pygame.event.post(pygame.event.Event(spriteevent))
            pygame.event.post(pygame.event.Event(bgevent))
    def change_colour(self):
        self.image.fill(random.choice(spritecolours))
sprites=pygame.sprite.Group(Sprite())
screen=pygame.display.set_mode((500,400))
pygame.display.set_caption("boundary sprite")
bgcolour='blue'
clock=pygame.time.Clock()
running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
        elif event.type==spriteevent:
            sprites.sprites()[0].change_colour()
        elif event.type==bgevent:
            bgcolour=random.choice(bgcolours)
    sprites.update()
    screen.fill(bgcolour)
    sprites.draw(screen)
    pygame.display.flip()
    clock.tick(60)
