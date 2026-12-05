import asyncio
import random


async def temp_sensor():
    """Симуляция работы датчиков температуры"""
    print("Считывание данных с датчика температуры")
    await asyncio.sleep(random.uniform(1, 3))
    temp = random.uniform(-10, 35)
    print(f"[Температура] Данные: {temp:.2f}")
    return temp


async def humidity_sensor():
    """Симуляция работы датчиков влажности"""
    print("Считывание данных с датчика влажности")
    await asyncio.sleep(random.uniform(1, 3))
    humidity = random.uniform(30, 90)
    print(f"[Влажность] Данные: {humidity:.2f}")
    return humidity


async def main():
    print("Запуск системы мониторинга теплицы...\n")

    results = await asyncio.gather(temp_sensor(), humidity_sensor())

    temp, humidity = results
    print(f"\nСредняя температура: {temp:.2f}°C")
    print(f"Средняя влажность: {humidity:.2f}%")


asyncio.run(main())
