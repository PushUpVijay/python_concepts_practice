import asyncio

async def task():
    print("Start task")
    await asyncio.sleep(2)
    print("End task")

asyncio.run(task())
