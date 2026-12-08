import pygame,random
pygame.init()
screen=pygame.display.set_mode((500,500))
tre=True
def redcolor():
    return random.choices(range(256),k=3)
while tre:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
    pygame.draw.rect(screen,redcolor(), pygame.Rect(20,60,100,100))
    pygame.display.update()