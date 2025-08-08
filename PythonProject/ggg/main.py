import sys
import math
from PyQt5.QtWidgets import QApplication, QWidget
from PyQt5.QtCore import QTimer, Qt, QPointF, QSize
from PyQt5.QtGui import QPainter, QPixmap, QTransform

class AdvancedBallGame(QWidget):
    def __init__(self):
        super().__init__()
        self.setFixedSize(800, 600)
        self.setWindowTitle("Продвинутая анимация шарика")
        
        # Загрузка спрайтов
        self.frames = [
            QPixmap("ball1.png").scaled(60, 60, Qt.KeepAspectRatio, Qt.SmoothTransformation),
            QPixmap("ball1.png").scaled(60, 60, Qt.KeepAspectRatio, Qt.SmoothTransformation),
            QPixmap("ball2.png").scaled(60, 60, Qt.KeepAspectRatio, Qt.SmoothTransformation),
            QPixmap("ball2.png").scaled(60, 60, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        ]
        
        # Параметры анимации
        self.current_frame = 0
        self.animation_phase = 0
        self.scale_factor = 1.0
        self.jump_height = 0
        self.rotation = 0
        
        # Физика движения
        self.position = QPointF(400, 300)
        self.velocity = QPointF(0, 0)
        self.target_direction = QPointF(0, 0)
        self.speed = 0.15
        self.friction = 0.92
        
        # Таймеры
        self.animation_timer = QTimer(self)
        self.animation_timer.timeout.connect(self.update_animation)
        self.animation_timer.start(50)  # 20 FPS для анимации
        
        self.physics_timer = QTimer(self)
        self.physics_timer.timeout.connect(self.update_physics)
        self.physics_timer.start(16)  # ~60 FPS для физики

    def update_animation(self):
        """Обновление кадров анимации и эффектов"""
        self.current_frame = (self.current_frame + 1) % len(self.frames)
        self.animation_phase = (self.animation_phase + 0.1) % (2 * math.pi)
        
        # Эффект пульсации
        self.scale_factor = 1.0 + 0.05 * math.sin(self.animation_phase * 2)
        
        # Эффект прыжка при движении
        if not self.velocity.isNull():
            self.jump_height = 5 * abs(math.sin(self.animation_phase * 3))
            self.rotation = 10 * math.sin(self.animation_phase * 1.5)
        
        self.update()

    def update_physics(self):
        """Обновление физики движения"""
        # Плавное изменение скорости
        self.velocity = self.velocity * self.friction + self.target_direction * self.speed
        
        # Обновление позиции
        self.position += self.velocity
        
        # Границы экрана с "отскоком"
        if self.position.x() < 30 or self.position.x() > self.width() - 30:
            self.velocity.setX(-self.velocity.x() * 0.7)
        if self.position.y() < 30 or self.position.y() > self.height() - 30:
            self.velocity.setY(-self.velocity.y() * 0.7)
        
        self.position.setX(max(30, min(self.width() - 30, self.position.x())))
        self.position.setY(max(30, min(self.height() - 30, self.position.y())))

    def keyPressEvent(self, event):
        """Обработка управления"""
        if event.key() == Qt.Key_Left:
            self.target_direction.setX(-1)
        elif event.key() == Qt.Key_Right:
            self.target_direction.setX(1)
        elif event.key() == Qt.Key_Up:
            self.target_direction.setY(-1)
        elif event.key() == Qt.Key_Down:
            self.target_direction.setY(1)
        
        # Увеличение скорости при удержании Shift
        if event.modifiers() & Qt.ShiftModifier:
            self.speed = 0.25
        else:
            self.speed = 0.15

    def keyReleaseEvent(self, event):
        """Остановка при отпускании клавиш"""
        if event.key() in (Qt.Key_Left, Qt.Key_Right):
            self.target_direction.setX(0)
        if event.key() in (Qt.Key_Up, Qt.Key_Down):
            self.target_direction.setY(0)

    def paintEvent(self, event):
        """Отрисовка с эффектами"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setRenderHint(QPainter.SmoothPixmapTransform)
        
        # Применение трансформаций
        transform = QTransform()
        transform.translate(self.position.x(), self.position.y() - self.jump_height)
        transform.rotate(self.rotation)
        transform.scale(self.scale_factor, self.scale_factor)
        painter.setTransform(transform)
        
        # Отрисовка текущего кадра
        painter.drawPixmap(-30, -30, self.frames[self.current_frame])
        
        # Тень (дополнительный эффект)
        shadow = QTransform()
        shadow.translate(self.position.x(), self.position.y() + 15)
        shadow.scale(1.0 - 0.3 * self.jump_height/5, 0.3)
        painter.setTransform(shadow)
        painter.setOpacity(0.2)
        painter.drawPixmap(-30, -30, self.frames[self.current_frame])

app = QApplication(sys.argv)
game = AdvancedBallGame()
game.show()
sys.exit(app.exec_())