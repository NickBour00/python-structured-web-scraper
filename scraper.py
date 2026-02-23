import requests
from bs4 import BeautifulSoup
import csv
import logging

logging.basicConfig(level=logging.INFO)

class StructuredScraper:

    def __init__(self, url):
        self.url = url

    def fetch_page(self):
        try:
            response = requests.get(self.url, timeout=10)
            response.raise_for_status()
            logging.info("Page fetched successfully.")
            return response.text
        except Exception as e:
            logging.error(f"Error fetching page: {e}")
            return None

    def parse_page(self, html):
        soup = BeautifulSoup(html, "html.parser")
        titles = soup.find_all("h2")

        data = []
        for title in titles:
            data.append({
                "title": title.get_text(strip=True)
            })

        logging.info(f"Extracted {len(data)} items.")
        return data

    def export_to_csv(self, data, filename="output.csv"):
        if not data:
            logging.warning("No data to export.")
            return

        keys = data[0].keys()
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=keys)
            writer.writeheader()
            writer.writerows(data)

        logging.info("Data exported to CSV.")

    def run(self):
        html = self.fetch_page()
        if html:
            data = self.parse_page(html)
            self.export_to_csv(data)


if __name__ == "__main__":
    url = "https://example.com"
    scraper = StructuredScraper(url)
    scraper.run()
