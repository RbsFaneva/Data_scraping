import requests
from bs4 import BeautifulSoup
import re
import time

# 1. Send request
url = "http://tenymalagasy.org/bins/alphaLists?lang=mg"
response = requests.get(url)

# 2. Check if successful
if response.status_code == 200:
    soup = BeautifulSoup(response.content, 'html.parser')
else:
    print(f"Failed: {response.status_code}")


# Select all <a> tags that are inside first <td> of each <tr> and the specific word
all_a = soup.select('tr > td:first-child > a')
links = soup.find_all('a', href=re.compile(r'/bins/teny2/'))

def scrape_all_pages(base_url, total_pages=1):
    """Scrape links across multiple pages"""
    
    all_words = []
    
    for page in range(1, total_pages + 1):
        print(f"Scraping page {page}...")
        
        # Adjust URL for pagination
        page_url = f"{base_url}?page={page}"
        
        response = requests.get(page_url)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Find links with 'abattoir' pattern
        for link in all_a:
            href = link['href']
            match = re.search(r'/bins/teny2/(\w+)', href)
            if match:
                word = match.group(1)  # word
                # print(f"Word: {word}")
                all_words.append({
                        'word': word,
                    })
        
        # Be polite
        time.sleep(1)
    
    return all_words

teny_gasy = []
teny_gasy= scrape_all_pages(url, total_pages=1)
print(teny_gasy)