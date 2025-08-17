import requests
from bs4 import BeautifulSoup
import csv
import json

# Fixed website URL (no input needed)
url = "https://quotes.toscrape.com"

try:
    # Send HTTP GET request to the website
    page = requests.get(url)
    page.raise_for_status()  # Raise error if request failed (404, 500, etc.)
except requests.exceptions.RequestException as e:
    print("❌ Error: Invalid URL or network issue.")
    print(e)
    exit()

# Parse the webpage content using BeautifulSoup
soup = BeautifulSoup(page.text, 'html.parser')

# Find all quote blocks on the page
quotes = soup.find_all('div', class_='quote')

# List to store extracted data
data = []

# Loop through each quote block and extract text + author
for q in quotes:
    text = q.find('span', class_='text').get_text().strip()
    author = q.find('small', class_='author').get_text().strip()
    data.append({'quote': text, 'author': author})

# If we found quotes, save them to CSV and JSON
if data:
    # Save to CSV file
    with open('quotes.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['quote', 'author'])
        writer.writeheader()
        writer.writerows(data)
    print("✅ CSV saved as quotes.csv")

    # Save to JSON file
    with open('quotes.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print("✅ JSON saved as quotes.json")

else:
    print("⚠️ No data found. The website may not have quotes in the expected format.")
