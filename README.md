# Rental Property Form Automation

## Overview

This project automates the process of collecting rental property information from a Zillow clone website and submitting each listing into a Google Form.

The project uses **BeautifulSoup** and **Requests** for web scraping, and **Selenium WebDriver** for browser automation.

---

## Features

* Scrapes rental property links
* Extracts property addresses
* Extracts rental prices
* Cleans the scraped data
* Automatically fills a Google Form for every property
* Uses Selenium's `WebDriverWait` for reliable automation

---

## Technologies Used

* Python
* BeautifulSoup
* Requests
* Selenium
* Chrome WebDriver

---

## Project Structure

```
Rental-Property-Form-Automation/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository.

```bash
git clone https://github.com/shriabhishek251/Rental-Property-Form-Automation.git
```

Navigate to the project folder.

```bash
cd Rental-Property-Form-Automation
```

Install the required dependencies.

```bash
pip install -r requirements.txt
```

---

## Configuration

Before running the project, replace the placeholder Google Form URL in `main.py`.

```python
GOOGLE_FORM = "YOUR_GOOGLE_FORM_LINK_HERE"
```

Also ensure that the XPath values correspond to your own Google Form fields if they differ.

---

## How It Works

1. Sends an HTTP request to the Zillow Clone website.
2. Parses the HTML using BeautifulSoup.
3. Extracts:

   * Property Links
   * Property Addresses
   * Property Prices
4. Opens the Google Form using Selenium.
5. Fills each property's details into the form.
6. Repeats until all listings are submitted.

---

## Learning Outcomes

Through this project, I learned:

* Web scraping using Requests and BeautifulSoup
* CSS Selectors
* Data cleaning techniques
* Browser automation with Selenium
* Explicit waits using `WebDriverWait`
* Automating repetitive tasks with Python

---

## Future Improvements

* Replace XPath locators with more stable selectors where possible.
* Add exception handling.
* Store scraped data in a CSV file before submission.
* Read the Google Form URL from a configuration file or environment variable.
* Support scraping multiple websites.

---

## Disclaimer

This project is created for educational purposes using the App Brewery Zillow Clone website.

## Author

Abhishek Kumar