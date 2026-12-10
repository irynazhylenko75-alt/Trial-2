import threading
import time
import requests

urls = [
    "https://www.bbc.com/news",
    "https://www.theguardian.com/international",
    "https://www.npr.org",
    "https://www.reuters.com",
    "https://www.nationalgeographic.com",
    "https://www.nasa.gov",
    "https://www.britannica.com",
    "https://www.merriam-webster.com",
    "https://www.gutenberg.org",
    "https://www.ted.com",
]

print("Sequential download")

def download_page(url):
    try:
        response = requests.get(url, timeout=20)

        if response.status_code == 200:
            print(f"Downloaded successfully: {url}")
            return response.text
        else:
            print(f"Failed to download: {url}")
            print(f"Status: {response.status_code}")

    except requests.RequestException as e:
        print(f"Error: {e}")


start_time = time.time()

for url in urls:
    download_page(url)

end_time = time.time()

sequential_time = end_time - start_time
print(f"Sequential time is {sequential_time: .2f} seconds")

print("Multithreaded download")
def download_page_thread(url):
    try:
        response = requests.get(url, timeout=20)

        if response.status_code == 200:
            print(f"Successfully downloaded: {url}")
        else:
            print(f"Status {response.status_code}: {url}")

    except requests.RequestException as e:
        print(f"Error: {e}")
threads = []

start_time = time.time()

for url in urls:
    thread = threading.Thread(
        target=download_page_thread,
        args=(url,)
    )

    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

end_time = time.time()

threading_time = end_time - start_time

print(f"\nMultithreaded download time: {threading_time:.2f} seconds")

print("Performance comparison: ")
print(f"Sequential download: {sequential_time:.2f} sseconds")
print(f"Multithreaded download : {threading_time:.2f} seconds")

speedup = sequential_time / threading_time

print(f"Speedup: {speedup:.2f} times")
