import pandas as pd
import unicodedata, unidecode
import time
import random
import pickle as pkl
from queue import Queue
import cloudscraper
from bs4 import BeautifulSoup

def verify_id(player: str, id: str) -> bool:
    url = f"https://www.basketball-reference.com/players/{id[0]}/{id}.html"
    print(url)
    time.sleep(random.uniform(3, 4))
    try:
        scraper = cloudscraper.create_scraper()
        response = scraper.get(url)
        if response.status_code != 200:
            return False
        response.encoding = 'utf-8' 
        html = response.text
        soup = BeautifulSoup(html, "html.parser")
        tag = soup.select_one("div#info.players div#meta div h1 span")
        print(tag)
        if not tag:
            return False
        extracted_name = tag.get_text(strip=True)
        normalized_name = (
            unidecode.unidecode(extracted_name)
            .replace("'", "")
            .replace(".", "")
        )
        print(player)
        print(normalized_name)
        return normalized_name.lower() == player.lower()
    except Exception:
        return False

def create_last_name_part_of_suffix(potential_last_names):
    last_names = ''.join(potential_last_names)
    if len(last_names) <= 5:
        return last_names[:].lower()
    else:
        return last_names[:5].lower()

def create_id(name: str):
    normalized_name = (
        unidecode.unidecode(name)
        .replace("'", "")
        .replace(".", "")
    )
    print(normalized_name)
    if normalized_name == 'Metta World Peace':
        return 'artesro01'
    if normalized_name == 'Nene':
        return 'hilarne01'
    parts = normalized_name.split()
    if len(parts) < 2:
        return None
    first_name = parts[0]
    surnames = parts[1:] 
    first_name_part = first_name[:2].lower() 
    for surname in reversed(surnames):
        last_name_part = surname[:5].lower()  
        for num in range(1, 10):
            suffix = last_name_part + first_name_part + f"0{num}"
            print(suffix)
            try:
                if verify_id(normalized_name, suffix):
                    return suffix
            except Exception:
                break
    return None