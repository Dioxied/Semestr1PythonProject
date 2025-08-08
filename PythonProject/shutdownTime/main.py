import pygame
from threading import Thread
import time
from pygame_widgets import button
import pygame_widgets
import os


pygame.init()
screen = pygame.display.set_mode((330, 100))
screen.fill((0, 255, 0))
sec = 1800

def shut():
    os.system("shutdown -s")

def sum():
    global sec
    sec += 1800

def timeOver():
    global sec
    font = pygame.font.Font(None, 80)
    while run:
        time.sleep(1)
        sec-=1
        strtime = f"{sec//3600}:{(sec-3600*(sec//3600))//60}:{sec%60}"
        screen.fill((0, 255, 0))
        text = font.render(strtime, True, (0, 0, 0))
        screen.blit(text, (10, 20))
        if sec < 1:
            shut()
        pygame.display.update()

butDontSleep = button.Button(screen, 220, 20, 80, 40, text="Не сплю", onClick=lambda: sum(),  inactiveColour=(0, 50, 200), hoverColour=(150, 0, 0), pressedColour=(0, 200, 20), radius = 20)

potok1 = Thread(target = timeOver)
potok1.start()
run = True
while run:
    events = pygame.event.get()
    for event in events:
        if (event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE) or event.type == pygame.QUIT:
            run = False
            break
    pygame_widgets.update(events)
    pygame.display.update()

pygame.quit()
potok1.join()
