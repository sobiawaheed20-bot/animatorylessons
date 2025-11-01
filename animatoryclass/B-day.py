import pygame
pygame.init()

WIDTH=500
HEIGHT=500

screen=pygame.display.set_mode((WIDTH,HEIGHT))
screen.fill("grey")

imi1=pygame.image.load("animatoryclass\images\cartooncake.jpg")
imis1=pygame.transform.scale(imi1,(500,400))
imi2=pygame.image.load("animatoryclass\images\cartoon-birthday-gift-waving-illustration-47752716.jpg")
imis2=pygame.transform.scale(imi2,(500,400))
while True:
    for event in pygame.event.get():
        if event.type ==pygame.QUIT:
            pygame.QUIT()

    screen.blit(imis1,(0,100))
    pygame.display.update()
    pygame.time.wait(100)
    screen.blit(imis2,(0,100))
    pygame.display.update()
    pygame.time.wait(100)


