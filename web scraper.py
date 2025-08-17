import requests
from bs4 import BeautifulSoup
import csv
import json

# Website to scrape
url = "https://quotes.toscrape.com"

try:
    # Get the page content
    response = requests.get(url)
    response.raise_for_status()  # Check for errors (like 404 or no internet)
except:
    print("❌ Could not fetch the website. Please check the URL or your internet.")
    exit()

# Parse the HTML content
soup = BeautifulSoup(response.text, "html.parser")

# Find all quote sections
quotes = soup.find_all("div", class_="quote")

# Store quotes and authors here
data = []

# Extract quote text and author
for q in quotes:
    text = q.find("span", class_="text").get_text()
    author = q.find("small", class_="author").get_text()
    data.append({"quote": text, "author": author})

# Save data if we found quotes
if data:
    # Save to CSV
    with open("quotes.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["quote", "author"])
        writer.writeheader()
        writer.writerows(data)
    print("✅ Quotes saved to quotes.csv")

    # Save to JSON
    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)
    print("✅ Quotes saved to quotes.json")

else:
    print("⚠️ No quotes found on the page.")
