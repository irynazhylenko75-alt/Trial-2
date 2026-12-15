
import time
import random
import asyncio

async def download_page(url: str):
    delay = random.randint(1, 5)

    start = time.perf_counter()

    await asyncio.sleep(delay)

    completed = time.perf_counter() - start

    print(f"Downloaded: {url} || Time: {completed:.2f} seconds")


async def main(urls: list):
    tasks = [download_page(url) for url in urls]

    await asyncio.gather(*tasks)


urls = [
    "https://www.zara.com",
    "https://www2.hm.com",
    "https://www.massimodutti.com",
    "https://www.mango.com",
    "https://www.uniqlo.com",
    "https://www.bershka.com",
    "https://www.pullandbear.com"
]

asyncio.run(main(urls))
