import requests
from bs4 import BeautifulSoup

def scrape_multiple(urls):
    content = []
    for url in urls:
        try:
            res = requests.get(url, timeout=10)
            soup = BeautifulSoup(res.text, "html.parser")
            text = [p.get_text(strip=True) for p in soup.find_all("p")]
            content.extend(text)
        except Exception as e:
            print(f"Failed {url}: {e}")
    return content

if __name__ == "__main__":
    urls = [
        "https://www.nasa.gov/about/", 
        "https://www.nasa.gov/mission_pages/",
        "https://www.mosdac.gov.in/",
        "https://www.isro.gov.in/"
    ]
    data = scrape_multiple(urls)
    with open("data/raw_text.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(data))

def scrape_static(url):
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')

        # Extract all text from <p> tags
        paragraphs = soup.find_all('p')
        content = [p.get_text(strip=True) for p in paragraphs if len(p.get_text(strip=True)) > 30]
        return content
    except Exception as e:
        print(f"❌ Failed to scrape {url}: {e}")
        return []

if __name__ == "__main__":
    urls = [
        "https://science.nasa.gov/solar-system",
        "https://www.mosdac.gov.in/livefeed",
        "https://www.esa.int/Science_Exploration/Space_Science"
    ]

    all_text = []
    for url in urls:
        print(f"🌐 Scraping: {url}")
        scraped = scrape_static(url)
        all_text.extend(scraped)

    # Create data/ folder if not exists
    import os
    os.makedirs("data", exist_ok=True)

    with open("data/raw_text.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(all_text))

    print(f"✅ Scraping complete. Total paragraphs saved: {len(all_text)}")
