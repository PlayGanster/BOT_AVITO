import subprocess
import os
from typing import Optional, List, Union
import time

class ADBController:
    def __init__(self, adb_path: str = "adb"):
        self.adb_path = adb_path
        self.device_id = None  # Можно указать конкретный device_id, если несколько устройств

    def run_adb_command(self, command: Union[str, List[str]]) -> str:
        """Выполняет ADB-команду и возвращает вывод."""
        if isinstance(command, str):
            command = command.split()
        
        result = subprocess.run(
            [self.adb_path] + command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
        )
        
        if result.returncode != 0:
            raise RuntimeError(f"ADB Error: {result.stderr}")
        
        return result.stdout.strip()

    def get_devices(self) -> List[str]:
        """Возвращает список подключенных устройств."""
        output = self.run_adb_command("devices")
        devices = [
            line.split("\t")[0] 
            for line in output.split("\n")[1:] 
            if "\tdevice" in line
        ]
        return devices

    def connect(self, device_id: Optional[str] = None):
        """Подключается к устройству (если не указано — берет первое)."""
        devices = self.get_devices()
        
        if not devices:
            raise RuntimeError("No devices found!")
        
        self.device_id = device_id if device_id else devices[0]
        print(f"Connected to device: {self.device_id}")

    def tap(self, x: int, y: int):
        """Нажимает на экран в координаты (x, y)."""
        self.run_adb_command(f"shell input tap {x} {y}")

    def swipe(self, x1: int, y1: int, x2: int, y2: int, duration_ms: int = 300):
        """Исправленная версия команды свайпа"""
        command = f"shell input swipe {x1} {y1} {x2} {y2} {duration_ms}"
        self.run_adb_command(command)

    def input_text(self, text: str):
        """Вводит текст (работает только если открыта клавиатура)."""
        self.run_adb_command(f'shell input text "{text}"')

    def russian_input_text(self, text: str, use_adb_keyboard: bool = True):
        """Вводит текст с поддержкой русского языка.
        
        Args:
            text: Текст для ввода (может содержать кириллицу)
            use_adb_keyboard: Использовать ADB Keyboard (True - рекомендуется)
        """
        if not text:
            return
        
        if use_adb_keyboard:
            # Экранируем кавычки для shell команды
            escaped_text = text.replace('"', '\\"')
            # Используем broadcast для ADB Keyboard
            self.run_adb_command(
                f'shell am broadcast -a ADB_INPUT_TEXT --es msg "{escaped_text}"'
            )
        else:
            # Альтернативный способ для ASCII символов
            for char in text:
                if char.isascii():
                    self.run_adb_command(f'shell input text "{char}"')
                time.sleep(0.1)  # Задержка между символами

    def press_key(self, keycode: str):
        """Нажимает системную кнопку (home, back, power и т. д.)."""
        self.run_adb_command(f"shell input keyevent {keycode}")

    def screenshot(self, save_path: str = "screenshot.png"):
        """Делает скриншот и сохраняет на ПК."""
        remote_path = "/sdcard/screen.png"
        self.run_adb_command(f"shell screencap -p {remote_path}")
        self.run_adb_command(f"pull {remote_path} {save_path}")
        self.run_adb_command(f"shell rm {remote_path}")
        print(f"Screenshot saved to: {save_path}")

    def swipe_with_curve(self, start_x, start_y, control_points, duration):
        """Simulates a curved swipe through multiple points."""
        from_x, from_y = start_x, start_y
        for (to_x, to_y) in control_points:
            self.swipe(
                x1=from_x,
                y1=from_y,
                x2=to_x,
                y2=to_y,
                duration_ms=max(50, duration // len(control_points))
            )
            from_x, from_y = to_x, to_y
            time.sleep(0.05)

    def install_apk(self, apk_path: str):
        """Устанавливает APK-файл."""
        self.run_adb_command(f"install {apk_path}")

    def uninstall_app(self, package_name: str):
        """Удаляет приложение по его package name."""
        self.run_adb_command(f"uninstall {package_name}")

    def start_activity(self, package: str, activity: str):
        """Запускает Activity приложения."""
        self.run_adb_command(f"shell am start -n {package}/{activity}")

    def get_current_activity(self) -> str:
        """Возвращает текущую активность (Activity)."""
        return self.run_adb_command("shell dumpsys window windows | grep mCurrentFocus")
    
    def get_screen_resolution(self) -> str:
        """Возвращает разрешение экрана."""
        return self.run_adb_command("shell wm size")
    
    def get_installed_packages(self) -> List[str]:
        """Возвращает список установленных пакетов."""
        output = self.run_adb_command("shell pm list packages")
        return [pkg.split(":")[1] for pkg in output.split("\n") if pkg]