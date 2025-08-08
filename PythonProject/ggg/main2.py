import sys
import pygame
from PyQt5.QtWidgets import QApplication, QWidget, QLabel
from PyQt5.QtCore import QTimer, Qt
from PyQt5 import QtGui

class GameWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setFixedSize(400, 300)
        self.setWindowTitle("Управляемый шарик")

        # QLabel для отображения
        self.label = QLabel(self)
        self.label.setGeometry(0, 0, 400, 300)
        
        # Инициализация Pygame
        pygame.init()
        self.screen = pygame.Surface((400, 300))
        self.ball_pos = [200.0, 150.0]
        self.ball_speed = 3.5
        self.direction = [0, 0]  # Направление движения [x, y]

        # Загрузка двух изображений шарика
        self.ball_images = [
            pygame.image.load("ball_frame1.png").convert_alpha(),
            pygame.image.load("ball_frame2.png").convert_alpha()
        ]
        self.current_frame = 0
        self.animation_speed = 0.1  # Скорость анимации
        self.frame_counter = 0
        
        # Таймер для плавного обновления
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_game)
        self.timer.start(16)  # ~60 FPS (1000ms/60 ≈ 16ms)

        self.animation_timer = QTimer(self)
        self.animation_timer.timeout.connect(self.update_animation)
        self.animation_timer.start(100)

    def update_animation(self):
        self.current_frame = 1 - self.current_frame  # Переключаем между 0 и 1

    def update_game(self):
        # Обновляем позицию
        self.ball_pos[0] += self.direction[0] * self.ball_speed
        self.ball_pos[1] += self.direction[1] * self.ball_speed
        # Границы экрана
        self.ball_pos[0] = max(20, min(380, self.ball_pos[0]))
        self.ball_pos[1] = max(20, min(280, self.ball_pos[1]))
        # Отрисовка
        self.screen.fill((0, 0, 0))
        # pygame.draw.circle(self.screen, (255, 0, 0), (int(self.ball_pos[0]), int(self.ball_pos[1])), 20)
        ball_rect = self.ball_images[self.current_frame].get_rect(center=self.ball_pos)
        self.screen.blit(self.ball_images[self.current_frame], ball_rect)
        # Конвертация в QPixmap
        img_str = pygame.image.tostring(self.screen, 'RGB')
        q_img = QtGui.QImage(img_str, 400, 300, QtGui.QImage.Format_RGB888)
        self.label.setPixmap(QtGui.QPixmap.fromImage(q_img))

    def keyPressEvent(self, event):
        """Обработка нажатий клавиш"""
        key = event.key()
        # Горизонталь
        if key == Qt.Key_Left:
            self.direction[0] = -1
        elif key == Qt.Key_Right:
            self.direction[0] = 1
        # Вертикаль
        if key == Qt.Key_Up:
            self.direction[1] = -1
        elif key == Qt.Key_Down:
            self.direction[1] = 1

    def keyReleaseEvent(self, event):
        """Обработка отпускания клавиш"""
        key = event.key()
        if key in (Qt.Key_Left, Qt.Key_Right):
            self.direction[0] = 0
        if key in (Qt.Key_Up, Qt.Key_Down):
            self.direction[1] = 0

app = QApplication(sys.argv)
window = GameWidget()
window.show()
sys.exit(app.exec_())