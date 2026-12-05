import asyncio
import random

files = [
    ("photo.jpg", 2),
    ("document.pdf", 3),
    ("video.mp4", 5),
    ("archive.zip", 1),
]

async def download_file(filename, delay):
    """Симулирует загрузку одного файла."""
    print(f"Начало загрузки: {filename}")
    await asyncio.sleep(delay)
    print(f"Загрузка завершена: {filename}")

async def main():
    tasks = []
    for filename, delay in files:
        task = asyncio.create_task(download_file(filename, delay))
        tasks.append(task)

    for task in tasks:
        await task

asyncio.run(main())
