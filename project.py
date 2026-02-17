from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

query = 'laptop'
file=0

for i in range(1,20):
    driver.get(f"https://www.amazon.in/s?k={query}&page={i}&xpid=CFfNPJusaWC5P&crid=1P1P9LR89KLXG&qid=1771240595&sprefix=lapto%2Caps%2C365&ref=sr_pg_2")

    # find ALL product cards
    elems = driver.find_elements(By.CLASS_NAME, "puis-card-container")

    print(f"{len(elems)} items found")

    for elem in elems:
        d=elem.get_attribute("outerHTML")
        with open(f"data/{query}-{file}.html", "w", encoding='utf-8') as f:
            f.write(d)
            file += 1
        print(elem.text)
        print("-" * 40)

    time.sleep(2)
driver.close()
