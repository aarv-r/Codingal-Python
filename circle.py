import pygame
pygame.init()
scren=pygame.display.set_mode((500,500))
done=True
while done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
    pygame.draw.circle(scren,(255,0,0),(60,60),30,10)
    pygame.draw.circle(scren,(128,0,128),(60,60),30)
    pygame.display.flip()
