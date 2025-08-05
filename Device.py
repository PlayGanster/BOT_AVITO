from Adb import ADBController
import time
from random import randint, uniform
import random
from math import sin, cos, pi

class DeviceAvito:
    def __init__(self, device_id: str = "random"):
        self.adb = ADBController(adb_path=r"C:\platform_tools\adb.exe")
        if device_id == "random":
            devices = self.adb.get_devices()
            device_id_random = randint(0, len(devices))
            self.device_id = device_id_random
        else:
            self.device_id = device_id
        self.adb.connect(self.device_id)

    def run_device(self):
        self.adb.press_key("KEYCODE_POWER")
        time.sleep(0.5)
        self.adb.swipe(x1=100, y1=600, x2=110, y2=0)
        time.sleep(0.5)
        self.adb.input_text("4585")
        self.adb.press_key(66)

    def shutdown_device(self):
        self.adb.press_key(187)
        time.sleep(0.5)
        self.adb.swipe(x1=520, y1=1840, x2=520, y2=340, duration_ms=200)
        time.sleep(2.5)
        self.adb.press_key("KEYCODE_POWER")

    def run_avito(self):
        self.adb.run_adb_command(f"shell am start -a android.intent.action.MAIN -c android.intent.category.LAUNCHER -p com.avito.android")

    def random_popup_close(self):
        for i in range(5):
            time_sleep = uniform(1, 4)
            time.sleep(time_sleep)
            xRandom = randint(40, 1040)
            yRandom = randint(350, 700)
            self.adb.tap(xRandom, yRandom)
            time_sleep = uniform(1, 5)
            time.sleep(time_sleep)
            self.adb.press_key("KEYCODE_BACK")
        
    def run_avito_automation(self):
        self.run_avito()  # Запускаем Avito
        time.sleep(3)     # Ждём загрузки
        # self.random_popup_close()

    def avito_search(self, search_query: str = ""):
        escaped_text = search_query.replace('"', '\\"')
        xRandom = randint(200, 600)
        yRandom = randint(120, 180)
        self.adb.tap(x=xRandom, y=yRandom)
        for symbol in escaped_text:
            time_sleep = uniform(0.3, 1)
            time.sleep(time_sleep)
            self.adb.russian_input_text(symbol)
        self.adb.press_key(66)

    def avito_messages(self):
        xWidthItemNavigation = 1080 // 5  # Use integer division
        xCordMessageStart = xWidthItemNavigation * 3
        xCordMessageEnd = xWidthItemNavigation * 4
        yCordMessageStart = 2280
        yCordMessageEnd = 2340
        xRandomTap = randint(int(xCordMessageStart), int(xCordMessageEnd))  # Convert to int
        yRandomTap = randint(yCordMessageStart, yCordMessageEnd)  # Convert to int
        self.adb.tap(xRandomTap, yRandomTap)

    def random_viewing_recommendations(self, max_iterations=random.randint(30, 100)):
        """Естественный скролл ленты с акцентом на движение вниз"""
        # Параметры экрана (подставьте свои значения)
        SCREEN_WIDTH = 1080
        SCREEN_HEIGHT = 2340
        
        print(max_iterations)
        for _ in range(max_iterations):
            # Случайная пауза между действиями (0.5-2.5 сек)
            time.sleep(random.uniform(0.5, 2.5))
            
            # 95% вниз, 5% вверх (вместо предыдущих 90/10)
            direction = 1 if random.random() < 0.05 else -1  # Только 5% chance на скролл вверх
            
            # Базовые координаты (центр экрана)
            start_x = random.randint(300, SCREEN_WIDTH - 300)
            start_y = random.randint(1000, SCREEN_HEIGHT - 500)
            
            # Длина скролла (основной скролл больше, обратный - меньше)
            if direction == -1:  # Если скролл вверх
                scroll_length = int(random.gauss(900, 200)) # Короткий скролл вверх
            else:  # Скролл вниз
                scroll_length = random.randint(200, 500)   # Основной скролл
                scroll_length = max(500, min(1300, scroll_length))
            
            # Конечная позиция с небольшим смещением
            end_x = start_x + random.randint(-30, 30)
            end_y = start_y + direction * scroll_length
            
            # Жесткая проверка границ (чтобы не уходить за экран)
            end_y = max(150, min(SCREEN_HEIGHT - 150, end_y))
            
            # Длительность свайпа (вверх - медленнее)
            duration = random.randint(300, 700) if direction == 1 else random.randint(500, 1000)
            
            # Выполняем основной свайп
            self.adb.swipe(
                x1=start_x,
                y1=start_y,
                x2=end_x,
                y2=end_y,
                duration_ms=duration
            )
            
            # После скролла вверх добавляем дополнительную паузу (как будто что-то просматриваем)
            if direction == -1:
                time.sleep(random.uniform(1.0, 2.5))
            
            # 15% chance сделать дополнительный микро-скролл (уточняющий)
            elif random.random() < 0.15:
                micro_scroll = random.randint(100, 300)
                self.adb.swipe(
                    x1=start_x,
                    y1=end_y,
                    x2=end_x + random.randint(-20, 20),
                    y2=end_y + micro_scroll,
                    duration_ms=random.randint(150, 300)
                )
                time.sleep(random.uniform(0.3, 0.8))