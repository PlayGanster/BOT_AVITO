from Device import DeviceAvito
import time
from random import uniform, randint
import math

def main():
    avitoOnlineViewing = DeviceAvito()
    cycle_count = 0
    
    while True:
        try:
            # Запуск основного цикла
            print(f"\n=== Начало цикла {cycle_count + 1} ===")
            
            # Основные действия
            avitoOnlineViewing.run_device()
            time.sleep(uniform(0.4, 0.7))
            
            avitoOnlineViewing.run_avito_automation()
            time.sleep(uniform(1.7, 2.1))
            
            avitoOnlineViewing.random_viewing_recommendations(max_iterations=randint(1,2))
            time.sleep(uniform(2.3, 4))
            
            # Дополнительные действия (каждый 3-5 циклов)
            if cycle_count % randint(3, 5) == 0:
                avitoOnlineViewing.avito_messages()
                time.sleep(uniform(1.7, 2.1))
                avitoOnlineViewing.random_viewing_recommendations(max_iterations=randint(1,2))
            
            avitoOnlineViewing.shutdown_device()
            # Пауза между циклами (29-46 минут)
            sleep_minutes = uniform(29, 46)
            sleep_seconds = math.floor(sleep_minutes * 60)
            print(f"Ожидание следующего запуска: {sleep_minutes:.1f} минут")
            time.sleep(sleep_seconds)
            
            cycle_count += 1
            
        except Exception as e:
            print(f"Произошла ошибка: {e}")
            print("Повторная попытка через 5 минут...")
            time.sleep(300)  # Ждем 5 минут при ошибке

if __name__ == "__main__":
    main()