import json
from pathlib import Path

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://www.rw-designer.com"
DATA_FILE = Path("scraped.json")
PAGES_TO_SCRAPE = range(1, 4)
REQUEST_TIMEOUT = 15


def build_page_url(page_number):
    return f"{BASE_URL}/cursor-library/set-{page_number * 40}"


def load_existing_items():
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (OSError, json.JSONDecodeError):
        return []


def save_items(items):
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(items, file, indent=4, ensure_ascii=False)


def scrape_page(page_number):
    url = build_page_url(page_number)
    print(f"Scraping da pagina {page_number}: {url}")

    response = requests.get(url, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    headings = soup.select(".setname")
    images = soup.select(".item > img")

    page_items = []

    for heading, image in zip(headings, images):
        title = heading.get_text(strip=True)
        image_path = image.get("src")

        if not title or not image_path:
            continue

        link = (
            f"{BASE_URL}{image_path}"
            .replace("cursor-teaser", "cursor-set")
            .replace(".png", "/")
        )

        page_items.append(
            {
                "titulo": title,
                "imagem": f"{BASE_URL}{image_path}",
                "link": link,
            }
        )

    print(f"Encontrados {len(page_items)} cursores na pagina {page_number}")
    return page_items


def merge_without_duplicates(existing_items, new_items):
    unique_items = {}

    for item in existing_items + new_items:
        link = item.get("link")
        if link:
            unique_items[link] = item

    return list(unique_items.values())


def main():
    print("Iniciando coleta de cursores...")
    items = load_existing_items()
    scraped_items = []

    for page_number in PAGES_TO_SCRAPE:
        try:
            scraped_items.extend(scrape_page(page_number))
        except requests.RequestException as error:
            print(f"Erro ao processar a pagina {page_number}: {error}")

    merged_items = merge_without_duplicates(items, scraped_items)
    save_items(merged_items)

    print(f"Coleta finalizada com {len(merged_items)} itens salvos em {DATA_FILE}.")


if __name__ == "__main__":
    main()
