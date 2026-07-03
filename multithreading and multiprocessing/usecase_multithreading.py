import threading
import requests # type: ignore
from bs4 import BeautifulSoup # type: ignore


# List of URLs to scrape
urls = [
    "https://www.example.com",
    "https://www.python.org",
    "https://www.wikipedia.org"
]


def fetch_content(url):
    """
    Fetch webpage content and count characters.
    """

    try:
        response = requests.get(url)

        soup = BeautifulSoup(response.content, "html.parser")

        text_length = len(soup.get_text())

        print(f"Fetched {text_length} characters from {url}")

    except Exception as e:
        print(f"Error fetching {url}: {e}")


# Store all threads
threads = []

# Create and start threads
for url in urls:
    thread = threading.Thread(
        target=fetch_content,
        args=(url,)
    )

    threads.append(thread)
    thread.start()

# Wait for all threads to complete
for thread in threads:
    thread.join()

print("\nAll webpages have been fetched.")