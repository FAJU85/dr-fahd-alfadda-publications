# scraper.py
import requests
from bs4 import BeautifulSoup
import json
import os
from datetime import datetime

URL = "https://scholar.google.com/citations?hl=ar&user=enjHMgZq418C&view_op=list_works&sortby=pubdate"

def scrape_publications():
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(URL, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')

    publications = []
    index = 1

    for item in soup.select('.gsc_a_tr'):
        title_elem = item.select_one('.gsc_a_t a')
        authors_journal = item.select('.gsc_a_t .gs_gray')
        year_elem = item.select_one('.gsc_a_y')

        if title_elem and len(authors_journal) >= 2 and year_elem:
            title = title_elem.text.strip()
            authors = authors_journal[0].text.strip()
            journal = authors_journal[1].text.strip()
            year = int(year_elem.text.strip()) if year_elem.text.strip().isdigit() else 0

            # Placeholder DOI (in real scraper, use CrossRef API)
            doi = f"10.1000/doi-{index}"

            publications.append({
                "index": index,
                "authors": authors,
                "title": title,
                "journal": journal,
                "year": year,
                "doi": doi
            })
            index += 1

    # Save to JSON
    os.makedirs('../data', exist_ok=True)
    with open('../data/publications.json', 'w', encoding='utf-8') as f:
        json.dump(publications, f, ensure_ascii=False, indent=2)

    print(f"✅ Scraped {len(publications)} publications at {datetime.now()}")

if __name__ == "__main__":
    scrape_publications()