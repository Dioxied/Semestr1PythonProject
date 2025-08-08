import pygame
import random
import time
import math
import pygame_widgets
from pygame_widgets.button import Button
import sqlite3


pygame.init()
FrameHeight = 498
FrameWidth = 600
screen = pygame.display.set_mode((FrameWidth, FrameHeight))
bg = pygame.image.load("image.png").convert()
scroll = 0
tiles = math.ceil(FrameWidth / bg.get_width()) + 1
status = "input"
user = ""

connection = sqlite3.connect('my_database.db')
cursor = connection.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS Users (
id INTEGER PRIMARY KEY,
username TEXT NOT NULL,
count INTEGER
)
''')
connection.commit()

text = pygame.font.Font(None ,35)
pygame.display.set_caption("Math game")
ballImg = pygame.image.load("im.png")
ballImg = pygame.transform.scale(ballImg, (44, 44))
clock = pygame.time.Clock()
pygame.display.set_icon(ballImg)
sound = pygame.mixer.Sound("mus.mp3")
sound_fly = pygame.mixer.Sound("fly.mp3")
sound_fly.set_volume(0.3)
sound_failed = pygame.mixer.Sound("failed.mp3")
sound.play(loops=-1)
record = 0
boost = 0
count = 0
cursor.execute("SELECT MAX(count) FROM Users")
record = cursor.fetchall()[0][0]
         
class Ball:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.color = (0, 0, 0)
        self.radius = 17
        self.vertical_velocity = 7
        self.gravity = 1 
        self.jump = 0

    def update(self):
        if self.y < 480:
            self.y += self.vertical_velocity
            self.y -= self.jump
            self.vertical_velocity += 1
            if self.jump > 0:
                self.jump -= 3
        else:
            if self.jump > 0:
                self.y -= self.jump
                self.jump -= 3        
class Wall:

    def __init__(self, y):
        self.x = 602
        self.y = y
        if (random.choice((1,2,3)) == 1):
            self.status = True
            self.color = (255, 215, 0)
        else:
            self.status = False
            self.color = (255, 255, 255)
        self.width = 25
        self.height = random.choice((30, 70, 110, 150, 190, 230, 270 , 310))

    def update(self, walls):
        global count
        if self.x < 220 and len(walls) <= 1:
            return 2
            

        elif self.x < -25:
            return 1
        else:
            wal1 = pygame.Surface((self.width, self.height))         
            wal2  = pygame.Surface((self.width, 498 - self.height))  
            wal1.fill(self.color)
            wal2.fill(self.color)
            screen.blit(wal1, (self.x, self.y))
            screen.blit(wal2, (self.x, self.y + self.height + 150))
            self.x -= 2
            return 0

endwindows = pygame.Surface((200, 230))
endwindows.fill((255,255,255))
text = pygame.font.Font(None, 40)
textmi = pygame.font.Font(None, 25)
textf = pygame.font.Font(None, 70)
text1 = text.render('Game Over', True, 'Black')


def uravnenie():
    global boost
    uravwindow = pygame.Surface((300, 170))
    uravwindow.fill((0, 0, 255))
    uravwindow2 = pygame.Surface((270, 140))
    uravwindow2.fill((255, 255, 255))
    run4 = True
    x1 = random.randint(1, 11)
    x2 = random.randint(1, 11)
    answer = ""
    while run4:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run4 = False
                pygame.quit()
                status = "exit"
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_0:
                    answer += '0'
                elif event.key == pygame.K_1:
                    answer += '1'
                elif event.key == pygame.K_2:
                    answer += '2'
                elif event.key == pygame.K_3:
                    answer += '3'
                elif event.key == pygame.K_4:
                    answer += '4'
                elif event.key == pygame.K_5:
                    answer += '5'
                elif event.key == pygame.K_6:
                    answer += '6'
                elif event.key == pygame.K_7:
                    answer += '7'
                elif event.key == pygame.K_8:
                    answer += '8'
                elif event.key == pygame.K_9:
                    answer += '9'
                elif event.key == pygame.K_BACKSPACE:
                    answer = answer[:-1]
                elif event.key == pygame.K_RETURN:
                    if int(answer) == x1 * x2:
                        uravwindow.fill((0, 255, 0))
                        boost *= 2
                        run4 = False
                    else:
                        uravwindow.fill((255, 0, 0))
                        boost = 1
                        run4 = False
        uravwindow.blit(uravwindow2, (15, 15))
        text1 = text.render(f'{x1} x {x2} = {answer}', True, 'Black')
        uravwindow2.fill((255, 255, 255))
        uravwindow2.blit(text1, (65, 55))
        screen.blit(uravwindow, (150, 150))
        pygame.display.update()
    time.sleep(2)


stat = -1
def set_stat(value):
    global stat
    stat = value

def end():
    button = Button(screen, 225, 205, 150, 50, text='Начать заново', fontSize=20, margin=20, nactiveColour=(198, 198, 198), hoverColour=(0, 255, 85), 
    pressedColour=(0, 208, 69), radius=20, onClick=lambda: set_stat(1))
    button2 = Button(screen, 225, 275, 150, 50, text='Главное меню', fontSize=20, margin=20, inactiveColour=(198, 198, 198), hoverColour=(255, 60, 60),
    pressedColour=(210, 53, 53), radius=20, onClick=lambda: set_stat(0))
    global status, count, record
    cursor.execute("SELECT count FROM Users WHERE username = ?", (user,))
    countuser = cursor.fetchall()[0][0]
    if countuser < count:
        cursor.execute('UPDATE Users SET count = ? WHERE username = ?', (count, user))
        connection.commit()
    cursor.execute("SELECT MAX(count) FROM Users")
    record = cursor.fetchall()[0][0]
    sound_failed.play()
    endwindows.blit(text1, (25, 20))
    run2 = True
    screen.blit(endwindows, (200, 130))
    while run2:
        for event in pygame.event.get():
            pygame_widgets.update(event)
            if event.type == pygame.QUIT:
                run2 = False
                status = "exit"
                break
        if stat == 1:
            run2 = False
            status = 'start'
            set_stat(-1)
        elif stat == 0:
            run2 = False
            status = "menu"
            set_stat(-1)

        pygame.display.update()


startwindows = pygame.Surface((300, 400))
startwindows.fill((255, 255, 255))
text2 = text.render('Math Game', False, 'Black')
def inputInAcc():
    butto6 = Button(screen, 225, 300, 150, 50, text='Вход', fontSize=20, margin=20, nactiveColour=(198, 198, 198), hoverColour=(0, 255, 85), 
    pressedColour=(0, 208, 69), radius=20, onClick=lambda: set_stat(4))
    butto7 = Button(screen, 225, 365, 150, 50, text='Регистрация', fontSize=20, margin=20, nactiveColour=(198, 198, 198), hoverColour=(0, 255, 85), 
    pressedColour=(0, 208, 69), radius=20, onClick=lambda: set_stat(5))
    global status, scroll, count, user
    textuser = ""
    run3 = True
    while run3:
        clock.tick(60)
        screen.blit(bg, (0, 0))
        i = 0
        while (i < tiles):
            screen.blit(bg, (bg.get_width()*i + scroll, 0))
            i += 1
        scroll -= 2
        if abs(scroll) > bg.get_width():
            scroll = 0
        startwindows.fill((255, 255, 255))
        startwindows.blit(text2, (80, 50))
        startwindows.blit(text.render("Введите ник: ", True, "Black"), (65, 100))
        startwindows.blit(text.render(textuser, True, "Black"), (100, 150))
        screen.blit(startwindows, (150, 50))
        if stat == 4:
            set_stat(-1)
            cursor.execute("SELECT username FROM Users")
            us = cursor.fetchall()
            for i in us:
                if textuser in i:
                    user = textuser
                    run3 = False
                    status = 'menu'
        elif stat == 5:
            run3 = False
            set_stat(-1)
            status ='registr'
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                run3 = False
                status = "exit"
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_BACKSPACE:
                    textuser = textuser[:-1]
            elif event.type == pygame.KEYDOWN and len(textuser) <= 9:
                textuser += str(event.unicode)
            
        pygame_widgets.update(events)
        pygame.display.update()
def register():
    button7 = Button(screen, 215, 365, 175, 50, text='Зарегистрироваться', fontSize=20, margin=20, nactiveColour=(198, 198, 198), hoverColour=(0, 255, 85), 
    pressedColour=(0, 208, 69), radius=20, onClick=lambda: set_stat(4))
    global status, scroll, count
    textuser = ""
    run3 = True
    while run3:
        clock.tick(60)
        screen.blit(bg, (0, 0))
        i = 0
        while (i < tiles):
            screen.blit(bg, (bg.get_width()*i + scroll, 0))
            i += 1
        scroll -= 2
        if abs(scroll) > bg.get_width():
            scroll = 0
        startwindows.fill((255, 255, 255))
        startwindows.blit(text2, (80, 50))
        startwindows.blit(text.render("Новый ник: ", True, "Black"), (75, 100))
        startwindows.blit(text.render(textuser, True, "Black"), (100, 150))
        screen.blit(startwindows, (150, 50))
        if stat == 4:
            set_stat(-1)
            cursor.execute("SELECT username FROM Users")
            us = cursor.fetchall()
            if textuser in us:
                pass
            else:
                cursor.execute("INSERT INTO Users (username, count) VALUES (?, ?)", (textuser, 0))
                connection.commit()
                run3 = False
                status = 'input'
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                run3 = False
                status = "exit"
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_BACKSPACE:
                    textuser = textuser[:-1]
            elif event.type == pygame.KEYDOWN and len(textuser) <= 9:
                textuser += str(event.unicode)
        pygame_widgets.update(events)
        pygame.display.update()


def main_menu():
    button3 = Button(screen, 225, 205, 150, 50, text='Начать игру', fontSize=20, margin=20, nactiveColour=(198, 198, 198), hoverColour=(0, 255, 85), 
    pressedColour=(0, 208, 69), radius=20, onClick=lambda: set_stat(1))
    button4 = Button(screen, 225, 275, 150, 50, text='Настройки', fontSize=20, margin=20, inactiveColour=(198, 198, 198), hoverColour=(0, 255, 85),
    pressedColour=(0, 208, 69), radius=20, onClick=lambda: set_stat(2))
    butto5 = Button(screen, 225, 345, 150, 50, text='Выход', fontSize=20, margin=20, nactiveColour=(198, 198, 198), hoverColour=(255, 60, 60), 
    pressedColour=(210, 53, 53), radius=20, onClick=lambda: set_stat(3))
    global status, scroll, count
    run3 = True
    while run3:
        clock.tick(60)
        screen.blit(bg, (0, 0))
        i = 0
        while (i < tiles):
            screen.blit(bg, (bg.get_width()*i + scroll, 0))
            i += 1
        scroll -= 2
        if abs(scroll) > bg.get_width():
            scroll = 0
        startwindows.fill((255, 255, 255))
        startwindows.blit(text2, (80, 50))
        screen.blit(startwindows, (150, 50))
        if stat == 1:
            run3 = False
            set_stat(-1)
            status = 'start'
        elif stat == 2:
            run3 = False
            set_stat(-1)
            status ='settings'
        elif stat == 3:
            run3 = False
            status = "exit"
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                run3 = False
                status = "exit"
        pygame_widgets.update(events)
        pygame.display.update()

font = pygame.font.Font(None, 36)
global_volume = 0.5
music_volume = 1.0
effects_volume = 0.3
def draw_slider(surface, x, y, width, height, value):
    """Рисует слайдер громкости"""
    pygame.draw.rect(surface, (100, 100, 100), (x, y, width, height))
    pygame.draw.rect(surface, (200, 200, 200), (x, y, width * value, height))
def settings():
    global status, scroll, count, global_volume, music_volume, effects_volume
    run4 = True
    while run4:
        clock.tick(60)
        i = 0
        while (i < tiles):
            screen.blit(bg, (bg.get_width()*i + scroll, 0))
            i += 1
        scroll -= 2

        if abs(scroll) > bg.get_width():
            scroll = 0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run4 = False
                status = "exit"
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    run4 = False
                    status = "menu"

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                
                if 200 <= mouse_x <= 400 and 210 <= mouse_y <= 230:
                    global_volume = (mouse_x - 200) / 200
                    sound_fly.set_volume(global_volume)
                    sound_failed.set_volume(global_volume)
                    sound.set_volume(global_volume)
                
                elif 200 <= mouse_x <= 400 and 280 <= mouse_y <= 300:
                    music_volume = (mouse_x - 200) / 200
                    sound.set_volume(music_volume)
                
                elif 200 <= mouse_x <= 400 and 350 <= mouse_y <= 370:
                    effects_volume = (mouse_x - 200) / 200
                    sound_fly.set_volume(effects_volume)
                    sound_failed.set_volume(effects_volume)
    
        startwindows.fill((255, 255, 255))
        text3 = text.render('Настройки', False, 'Black')
        text4 = textmi.render('ESC - Вернуться в главное меню', False, 'Black')
        startwindows.blit(text3, (80, 50))
        startwindows.blit(text4, (15, 350))

        draw_slider(startwindows, 50, 160, 200, 20, global_volume)
        draw_slider(startwindows, 50, 230, 200, 20, music_volume)
        draw_slider(startwindows, 50, 300, 200, 20, effects_volume)

        startwindows.blit(font.render("Общая громкость", True, (0, 0, 0)), (50, 130))
        startwindows.blit(font.render("Музыка", True, (0, 0, 0)), (50, 200))
        startwindows.blit(font.render("Эффекты", True, (0, 0, 0)), (50, 270))
        screen.blit(startwindows, (150, 50))
        
        pygame.display.update()
def start_game():
    global record, scroll, count, status, boost
    boost = 1
    count = 0
    walls = []
    wal1 = Wall(0)
    walls.append(wal1)    
    ball = Ball(220, int(498/2))
    run = True
    while run:
        clock.tick(60)
        screen.blit(bg, (0, 0))

        i = 0
        while (i < tiles):
            screen.blit(bg, (bg.get_width()*i + scroll, 0))
            i += 1
        scroll -= 2

        if abs(scroll) > bg.get_width():
            scroll = 0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                status = "exit"
            if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                ball.jump = 15
                ball.vertical_velocity = -5
                sound_fly.play()

        for wal in walls:
                if (wal.update(walls) == 1):
                    walls.remove(wal)
                elif (wal.update(walls) == 2):
                    wal12 = Wall(0)
                    walls.append(wal12)
                    count = count + 1 + boost
                    # with open("Record.txt", "a+", encoding="utf-8") as file:
                    #     file.seek(0)
                    #     record = int(file.read())
                    #     if record <= count:
                    #         record = count
                    # with open("Record.txt", "w", encoding="utf-8") as file:
                    #     file.write(str(record)) 
                if wal.x + wal.width + 10 <= ball.x and wal.status == True:
                    wal.status = False
                    uravnenie()

                if (((wal.x < ball.x + ball.radius < wal.x + wal.width) and ((wal.y + wal.height >= ball.y - ball.radius) or (wal.y + wal.height + 150 <= ball.y + ball.radius)))
                    or ((wal.x < ball.x - ball.radius < wal.x + wal.width) and ((wal.y + wal.height >= ball.y - ball.radius) or (wal.y + wal.height + 150 <= ball.y + ball.radius)))):
                    status = "end"
                    run = False

        ball.update()
        # pygame.draw.circle(screen, ball.color,(ball.x, ball.y), ball.radius)
        textConut = text.render(f"Count: {count}", True, "Yellow")
        screen.blit(textConut, (30, 60))
        textRecord = text.render(f"Record: {record}", True, "Yellow")
        screen.blit(textRecord, (30, 30))
        screen.blit(ballImg, (ball.x - 24, ball.y - 21))
        pygame.display.update()


while  __name__ == "__main__":
    if (status == "input"):
        inputInAcc()
    elif (status == "registr"):
        register()
    elif (status == "menu"):
        main_menu()
    elif (status == "settings"):
        settings()
    elif (status == "start"):
        start_game()
    elif (status == "end"):
        end()
    elif (status == "exit"):
        break
connection.close()
pygame.quit() 