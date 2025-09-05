from selenium import webdriver
from bs4 import BeautifulSoup
import time
import csv
import re

driver = webdriver.Chrome()
driver.get("https://www.tripadvisor.com/Hotel_Review-g776025-d549052-Reviews-Bella_Vista_Hotel_Studios-Benitses_Corfu_Ionian_Islands.html")

def has_emoji(text):
    return bool(re.search(r'[\U00010000-\U0010ffff]', text))


time.sleep(3)
html = driver.page_source
soup = BeautifulSoup(html, "lxml")

reviews = soup.find_all("span", {"class": "JguWG"})
review_texts = [r.text.strip() for r in reviews]
guest_reviews = [r for r in review_texts if not r.startswith("Dear") and not has_emoji(r)]


with open("tripadvisor_reviews.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["review"])
    for review in guest_reviews:
        writer.writerow([review])

driver.quit()

