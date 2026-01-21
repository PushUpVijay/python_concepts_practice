#write python code learning await concept easy to understand
#Sure! Here's a simple example to help you understand the concept of `await` in Python using `asyncio`.
#```python
'''
import asyncio
from aiohttp import web
from aiohttp.client import HTTPConnection
from aiohttp.client import HTTPException
from aiohttp.client import HTTPResponse
from aiohttp.client import HTTPResponseFactory
from aiohttp.client import HTTPResponse
async def fetch_data(url):
    print(f"Fetching data from {url}...")
    await asyncio.sleep(2)  # Simulate a network delay
    return f"Data from {url}"


'''
import asyncio

async def fetch_data(url):
    print(f"Fetching {url}...")
    await asyncio.sleep(2)  # Simulates network delay
    return f"Data from {url}"

async def main():
    # Without await, this would return a coroutine object (not the actual data)
    result = await fetch_data("https://api.example.com")
    print(result)

# Run the async function
asyncio.run(main())