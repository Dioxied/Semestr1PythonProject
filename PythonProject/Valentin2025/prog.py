import pygame
import random
from screeninfo import get_monitors
for m in get_monitors():
    s = str(m).replace(' width=','').replace(" height=", '').split(",")
    break



pygame.init()
screen = pygame.display.set_mode((int(s[2]), int(s[3])), pygame.NOFRAME)
grey_blur = pygame.image.load("grey_blur.png")
heart_img = pygame.image.load("pngwing.com.png")
bg = pygame.transform.scale(pygame.image.load("gosling.jpg"), (int(s[2]), int(s[3])))
mus = pygame.mixer.Sound("0207.mp3")


class heart:
    def __init__(self):
        self.x = random.randint(0, int(s[2]))
        size = random.choice((35, 45, 55, 65, 75, 85, 95, 105))
        self.y = -size
        self.heart = pygame.transform.scale(heart_img, (size, size))
        self.blur = pygame.transform.scale(grey_blur, (size, size))
        self.speed = random.randint(0, 4)
    def update(self):
        self.y += self.speed
    def drawHeart(self):

        screen.blit(self.heart, (self.x, self.y))
        # screen.blit(self.blur, (self.x, self.y))

hearts = []
mus.play()
run = True
while run:
    screen.blit(bg, (0, 0))
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            run = False
            break

    if random.randint(1, 5) == 1:
        her = heart()
        hearts.append(her)
    
    for i in hearts:
        i.drawHeart()
        i.update()
        

    pygame.display.update()
pygame.quit()


