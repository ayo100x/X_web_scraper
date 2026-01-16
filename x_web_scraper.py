#!/usr/bin/env python3

import re
import os
import time
import random
import csv
from datetime import datetime
from urllib.request import urlopen, Request
from openpyxl import Workbook
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# ------------------------------
# 🔹 Configurable Options
# ------------------------------
save_excel = True  # Save emails to Excel
save_csv = True    # Save emails to CSV
use_selenium = True  # Enable Selenium for JavaScript-rendered pages
use_proxies = False  # Set to True if you want to use proxies

# 🔹 List of user-agents to rotate
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
]

# 🔹 Proxy settings (Modify if using proxies)
PROXIES = {
    "http": "http://username:password@proxy_address:port",
    "https": "https://username:password@proxy_address:port"
}

# 🔹 Setup Excel workbook
book = Workbook()
sheet = book.active

def login_with_selenium(driver, login_url, username, password):
    """ Automate the login process with Selenium """
    print(f" Logging into: {login_url}")

    driver.get(login_url)

    # Find the username and password fields and log in
    username_field = driver.find_element(By.ID, "username")  # Adjust with the correct form field ID
    password_field = driver.find_element(By.ID, "password")  # Adjust with the correct form field ID
    login_button = driver.find_element(By.ID, "login-button")  # Adjust with the correct button ID

    username_field.send_keys(username)
    password_field.send_keys(password)
    login_button.click()

    # Wait for the page to load after login
    time.sleep(random.uniform(2, 5))

def fetch_webpage(url, login_url=None, username=None, password=None):
    """ Fetch webpage source using either urllib or Selenium, with login if needed """
    try:
        print(f"\n Fetching webpage: {url}")

        headers = {'User-Agent': random.choice(USER_AGENTS)}
        req = Request(url, headers=headers)
        response = urlopen(req)
        return response.read()

    except Exception as e:
        print(f"⚠️ URL failed with urllib. Trying Selenium... ({e})")

        if use_selenium:
            return fetch_with_selenium(url, login_url, username, password)

        print("Failed to fetch webpage.")
        return None

def fetch_with_selenium(url, login_url=None, username=None, password=None):
    """ Fetch dynamically loaded pages using Selenium """
    print(" Using Selenium for JavaScript-rendered content...")

    options = Options()
    options.add_argument("--headless")  # Run in headless mode (no GUI)
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument(f"user-agent={random.choice(USER_AGENTS)}")

    service = Service("path/to/chromedriver")  # Change to your ChromeDriver path
    driver = webdriver.Chrome(service=service, options=options)

    if login_url:
        login_with_selenium(driver, login_url, username, password)  # Log in if login URL is provided

    driver.get(url)
    time.sleep(random.uniform(2, 5))  # Random delay to avoid detection
    page_source = driver.page_source
    driver.quit()
    return page_source

def extract_data(page, filename):
    """ Extract emails & phone numbers and save them """
    print("\n Extracting emails and phone numbers...")

    soup = BeautifulSoup(page, 'html.parser')
    text = soup.get_text()

    # 🔍 Regex patterns
    phone_numbers = set(re.findall(r"((?:\d{3}|\(\d{3}\))?(?:\s|-|\.)?\d{3}(?:\s|-|\.)\d{4})", text))
    emails = set(re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text))

    # ✅ Show extracted data
    print("\n📞 Phone Numbers Found:")
    for i, phone in enumerate(phone_numbers, 1):
        print(f"{i}. {phone}")

    print("\n Email Addresses Found:")
    for i, email in enumerate(emails, 1):
        print(f"{i}. {email}")

    # 🔹 Save to Excel
    if save_excel:
        for email in emails:
            sheet.append([email])
        book.save(f"{filename}.xlsx")
        print(f" Data saved in {filename}.xlsx")

    # 🔹 Save to CSV
    if save_csv:
        with open(f"{filename}.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Emails"])
            for email in emails:
                writer.writerow([email])
        print(f" Data saved in {filename}.csv")

    print("\n🎉 Scraping completed!")

def main():
    """ Main function to run the scraper """
    url = input("\nEnter webpage URL (include http/https): ")
    filename = input("Enter a filename to save data (without extension): ")

    # For login-enabled pages, provide the login URL and credentials
    login_url = input(" Enter login URL (if required, else press Enter): ")
    if login_url:
        username = input("Enter username: ")
        password = input("Enter password: ")
        page = fetch_webpage(url, login_url, username, password)
    else:
        page = fetch_webpage(url)

    if page:
        extract_data(page, filename)
    else:
        print("Failed to fetch page. Exiting...")

if __name__ == "__main__":
    main()
