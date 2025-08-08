import pygame
from screeninfo import get_monitors
for m in get_monitors():
    s = str(m).replace(' width=','').replace(" height=", '').split(",")
    break



pygame.init()
screen = pygame.display.set_mode((int(s[2]), int(s[3])), pygame.NOFRAME)


center_displayX = int(s[2])/2
center_displayY = int(s[3])/2

heart = []
heart_one = []

def save_pos(heart1, heart2):
    with open ("conf.txt", "+w") as file:
        for i in heart1:
            file.write(i+"\n")
        for i in heart2:
            file.write(i+'\n')

invers = False

text = pygame.font.Font(None, 50)
radius = 10
run = True
while run:
    screen.fill((0, 0, 0))
    mouse = pygame.mouse.get_pos()
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            run = False
            break
        if event.type == pygame.KEYDOWN and event.key == pygame.K_UP:
            radius+=1
        if event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN:
            if radius == 1:
                pass
            else:
                radius-=1

        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if invers == False:
                invers = True
            else:
                invers = False
        if invers == True:
            if event.type == pygame.MOUSEBUTTONDOWN:
                circle = f'pygame.draw.circle(screen, (255, 255, 255), ({mouse[0]}, {mouse[1]}), {radius})'
                heart.append(circle)
                circle_one = f'pygame.draw.circle(screen, (255, 255, 255), ({mouse[0] - 2 * (mouse[0]-center_displayX)}, {mouse[1]}), {radius})'
                heart_one.append(circle_one)

            if event.type == pygame.KEYDOWN and event.key == pygame.K_q:
                heart.remove(heart[-1]) if len(heart) != 0 else print()
                heart_one.remove(heart_one[-1]) if len(heart_one) != 0 else print()
            
        if invers == False:
            if event.type == pygame.MOUSEBUTTONDOWN:
                circle = f'pygame.draw.circle(screen, (255, 255, 255), ({mouse[0]}, {mouse[1]}), {radius})'
                heart.append(circle)

            if event.type == pygame.KEYDOWN and event.key == pygame.K_q:
                heart.remove(heart[-1]) if len(heart) != 0 else print()

        if event.type == pygame.KEYDOWN and event.key == pygame.K_s:
            save_pos(heart, heart_one)


    for i in heart:
        eval(i)
    for i in heart_one:
        eval(i)

    if invers:
        pygame.draw.line(screen,(0, 0, 255), (center_displayX, 0), (center_displayX, int(s[3])), 2)
    textRAD = text.render(str(radius), False, (255, 255, 255))
    screen.blit(textRAD, (int(s[2])-50,int(s[3])-50))
    pygame.display.update()
pygame.quit()


