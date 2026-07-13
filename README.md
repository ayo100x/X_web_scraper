Install Python (if not installed)
The script requires Python 3.x

Check if Python is installed by running:

- 'python --version'
If Python is not installed, you can download it from https://www.python.org/downloads/


Install Required Python Packages
The script uses several libraries that must be installed first.

Install All Dependencies
Run the following command in the terminal or command prompt:

'pip install beautifulsoup4 openpyxl selenium requests lxml'

Download ChromeDriver (for Selenium)
If the webpage loads content dynamically (JavaScript), we need Selenium with ChromeDriver.

Download ChromeDriver that matches your Google Chrome version:
-> Download ChromeDriver

Extract it and place it in the same folder as the script.

Check Your Chrome Version
Open Chrome → Click ⋮ (3 dots) → Help → About Google Chrome

Download the corresponding ChromeDriver version.

Set Up ChromeDriver Path
Modify this line in the script to point to your ChromeDriver location:
- 'service = Service("/path/to/chromedriver")  # Change this!'


(Optional) Proxy Support
If you want to scrape anonymously and avoid getting blocked, you can use proxies.

Update the PROXIES dictionary in the script:

-   PROXIES = {
    "http": "http://username:password@proxy_address:port",
    "https": "https://username:password@proxy_address:port"
}

Run the Script

- 'python x_web_scraper.py'


 Example Run

🔗 Enter webpage URL (include http/https): https://example.com
💾 Enter a filename to save data (without extension): contacts_data

Output Files: ✔ contacts_data.xlsx
              ✔ contacts_data.csv

FEATURES OF THE x_web_scraper.py:
✔ Works on webpages that requires login
✔ Automates extraction of phone numbers & emails
✔ Saves to Excel (.xlsx) and can be modified to support CSV
✔ Handles JavaScript pages using Selenium
✔ Works for multiple websites
✔ Removes duplicates and shows statistics
✔ User-friendly (asks for input, prints results, saves files properly)



DISCLAIMER! USE ETHICALLY, Arigato.
