import asyncio
import aiohttp

async def fetch_content(url:str):
    try:
        timeout = aiohttp.ClientTimeout(total=20)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url) as resp:
                content = await resp.text()
                return resp.status
                
    except asyncio.TimeoutError:
        return "Error: request timed out"

    except aiohttp.ClientConnectionError as e:
        return f"Connection error: {e}"

    except aiohttp.ClientError as e:
        return f"Request error: {e}"

    except Exception as e:
        return f"Unexpected error: {e}"

async def fetch_all(urls:list):
    tasks = [fetch_content(url) for url in urls]
    results = await asyncio.gather(*tasks)


    for url, status in zip(urls, results):
        print((f"URL: {url}, Status: {status}"))

if __name__ == "__main__":
    asyncio.run(fetch_all([
        "https://httpbin.org/delay/3",
        "https://httpbin.org/delay/2",
        "https://httpbin.org/delay/4",
        "https://httpbin.org/wrong/",
        "https://httpbin.org/delay/1",
        "https://hard.rozetka.com.ua/ua/videocards/c80087/"
    ]))
