import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime

def scrape_blog(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print(f"Failed to fetch page. Status code: {response.status_code}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    posts = []

    # Grab all article tags (works on most blogs)
    articles = soup.find_all("article")

    for article in articles:
        title_tag = article.find(["h1", "h2", "h3"])
        link_tag = article.find("a")

        title = title_tag.text.strip() if title_tag else "No title"
        link = link_tag.get("href") if link_tag else "No link"

        posts.append({
            "title": title,
            "link": link
        })

    return posts


def save_to_csv(posts, filename):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["title", "link"])
        writer.writeheader()
        writer.writerows(posts)
    print(f"Saved {len(posts)} posts to {filename}")


# --- Run it ---
url = "https://blog.hubspot.com/marketing"  # swap any blog URL here
posts = scrape_blog(url)

for post in posts[:5]:  # preview first 5
    print(post["title"])
    print(post["link"])
    print("---")

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
save_to_csv(posts, f"blog_posts_{timestamp}.csv")