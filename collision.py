import pygame
pygame.init()
screen=pygame.display.set_mode((400,600))
pygame.display.set_caption("collision")
white = (255,255,255)
green = (0,255,0)
red = (255,0,0)
player=pygame.Rect(60,60,60,60)
gold=pygame.Rect(300,200,60,60)
run=True
p_visibility=True
speed=50
g_visibility=True
while run:
    pygame.time.delay(100)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
    is1=pygame.key.get_pressed()
    if is1[pygame.K_LEFT] or is1[pygame.K_a]:
        player.x-=speed
    if is1[pygame.K_RIGHT] or is1[pygame.K_d]:
        player.x+=speed
    if is1[pygame.K_UP] or is1[pygame.K_w]:
        player.y-=speed
    if is1[pygame.K_DOWN] or is1[pygame.K_s]:
        player.y+=speed
    if player.colliderect(gold):
        g_visibility=False
    screen.fill(white)
    if p_visibility:
        pygame.draw.rect(screen,red,player)
    if g_visibility:
        pygame.draw.rect(screen,green,gold)
    
    pygame.display.flip()