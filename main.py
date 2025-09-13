import requests
from bs4 import BeautifulSoup
import time
import json


def scraped_urls(urls):
    urls = "https://www.rw-designer.com"

    return urls


def main():
    data_json = "scraped.json"
    urls = 0

    print("conectando")
    time.sleep(1)

    print("conectado")
    time.sleep(1)

    for page in range(1, 4):
        print("*")
        print(f"Na página {page}")

        url_data = scraped_urls(urls) + f"/cursor-library/set-{page * 40}"
        print(f"Scraping the url {url_data}")
        print(f"Encontrado {len(url_data)} cursores")

        response = requests.get(url_data)

        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            headings = soup.select(".setname")
            images = soup.select(".item > img")

        lista = []

        try:
            with open(data_json, "r", encoding="utf-8") as arquivo_leitura:
                lista = json.load(arquivo_leitura)
        except (IOError, json.JSONDecodeError):
            pass

        for heading, img in zip(headings, images):
            texto = heading.text.strip()
            img_url = img.get("src")

            link = scraped_urls(urls) + img_url.replace(
                "cursor-teaser", "cursor-set"
            ).replace(".png", "/")

            print(f"{texto}\n{img_url}\n {link}")

            lista.append(
                {
                    "titulo": texto,
                    "imagem": scraped_urls(urls) + img_url,
                    "link": link,
                }
            )

        with open(data_json, "w", encoding="utf-8") as arquivo:
            print("Escrevendo o json")
            json.dump(lista, arquivo, indent=4, ensure_ascii=False)

    time.sleep(1)
    print("Pronto")


main()
