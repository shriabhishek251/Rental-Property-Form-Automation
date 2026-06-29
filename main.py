from bs4 import BeautifulSoup
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# ----------------------------- CONFIGURATION ----------------------------- #

GOOGLE_FORM = "YOUR_GOOGLE_FORM_LINK_HERE"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_5) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/84.0.4147.125 Safari/537.36"
    ),
    "Accept-Language": "en-GB,en-US;q=0.9,en;q=0.8"
}


# ----------------------------- SCRAPE DATA ----------------------------- #

response = requests.get(
    "https://appbrewery.github.io/Zillow-Clone/",
    headers=HEADERS
)

soup = BeautifulSoup(response.text, "html.parser")


# Property Links
all_links = [
    link["href"]
    for link in soup.select(".StyledPropertyCardDataWrapper a")
]

# Property Addresses
all_addresses = [
    address.get_text().replace(" | ", " ").strip()
    for address in soup.select(".StyledPropertyCardDataWrapper address")
]

# Property Prices
all_prices = [
    price.get_text().replace("/mo", "").split("+")[0]
    for price in soup.select(".PropertyCardWrapper span")
    if "$" in price.text
]

assert len(all_links) == len(all_addresses) == len(all_prices)

print(f"Properties Found : {len(all_links)}")


# ----------------------------- SELENIUM ----------------------------- #

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)

wait = WebDriverWait(driver, 10)

for i in range(len(all_links)):

    driver.get(GOOGLE_FORM)

    address = wait.until(
        EC.presence_of_element_located((
            By.XPATH,
            '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input'
        ))
    )

    price = wait.until(
        EC.presence_of_element_located((
            By.XPATH,
            '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input'
        ))
    )

    link = wait.until(
        EC.presence_of_element_located((
            By.XPATH,
            '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input'
        ))
    )

    submit_button = wait.until(
        EC.element_to_be_clickable((
            By.XPATH,
            '//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div'
        ))
    )

    address.send_keys(all_addresses[i])
    price.send_keys(all_prices[i])
    link.send_keys(all_links[i])

    submit_button.click()

print("All properties submitted successfully!")

driver.quit()