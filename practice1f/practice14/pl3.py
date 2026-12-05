import asyncio

async def message(message):
    await asyncio.sleep(1)
    print(message)

async def main():
    await asyncio.gather(
        message("Hello"),
        message("World"),
    )

asyncio.run(main())
