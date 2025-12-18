import re
import time
import requests
import csv
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def scrape_all_pages(base_url, total_pages=1 ):
    """Scrape links across multiple pages"""
    
    all_words = []            
    print(f"Scraping pages ...")

    for url in base_url:
        response = requests.get(url)

        # 2. Check if successful
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
        else:
            print(f"Failed: {response.status_code}")

        # Select all <a> tags that are inside first <td> of each <tr> and the specific word
        word = soup.select('tr > td:first-child > a:first-child')
        links = soup.find_all('a', href=re.compile(r'/bins/teny2/'))
        # for page in range(1, total_pages + 1):
        print(f"...")

        for link in word:
            href = link['href']
            match = re.search(r'/bins/teny2/(\w+)', href)
            if match:
                word = match.group(1)
                all_words.append({
                        'teny': word,
                })
                print(word)
                
        # Be polite
        time.sleep(0.1)
    
    return all_words

# # 1. Send request
urls = [
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=a-aba",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=abe-akak",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=akal-am",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=an",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=ao-az",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=b-c",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=d",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=e",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=f-fal",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=fam",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=fana",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=fand-fanz",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=fao-fie",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=fifa",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=fife-fil",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=fim-fir",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=fis-fz",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=g",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=h",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=i",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=j",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=k",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=l",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=m-mal",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=mam",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=mana",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=mand-manz",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=mao-miaz",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=mib-mie",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=mif",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=mig-mis",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=mit-moz",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=mpa",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=mpb-mph",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=mpi",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=n",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=o",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=p",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=r",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=s",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=t-taf",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=tag-taz",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=tb-tn",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=to-u",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=v-vaz",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=vb-vz",
    "http://tenymalagasy.org/bins/alphaLists?lang=mg&range=w-z",
]

teny_gasy = []
teny_gasy = scrape_all_pages(urls, total_pages=1)

# Save to CSV file
csv_filename = "malagasy_dictionary.csv"
    
with open(csv_filename, 'w', newline='', encoding='utf-8') as csvfile:
    # Define the column headers
    fieldnames = ['teny']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
    # Write header and data
    writer.writeheader()
    writer.writerows(teny_gasy)
    
print(f"\n✅ Successfully saved {len(teny_gasy)} words to '{csv_filename}'")
