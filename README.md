# CodeAlpha Web Scraping Project

## Project Introduction
This is a beginner-friendly Python web scraping application built for the **CodeAlpha Data Analytics Internship**. It connects to a publicly available demo bookstore ([Books to Scrape](https://books.toscrape.com/)), parses HTML content to extract book details, and saves the collected records into a structured CSV dataset (`scraped_data.csv`).

## CodeAlpha Internship Task 1
- **Domain:** Data Analytics
- **Task:** Task 1 — Web Scraping
- **Repository Name:** `CodeAlpha_WebScraping`
- **Target Website:** `https://books.toscrape.com/` (a public sandbox designed for learning web scraping)

## Project Objective
Build a simple, well-structured Python script that:
1. Connects to `https://books.toscrape.com/` and checks the HTTP response status.
2. Parses the webpage HTML using BeautifulSoup.
3. Extracts each book's **Title**, **Price**, and **Availability**.
4. Stores the extracted records in a Python list, converts it to a Pandas DataFrame, and exports it to `scraped_data.csv`.

## Technologies Used
- **Python 3** — Core programming language.
- **Requests** — Sends HTTP GET requests and handles network/HTTP errors.
- **BeautifulSoup4 (`bs4`)** — Parses HTML and locates book elements.
- **Pandas** — Converts the extracted list into a DataFrame and writes `scraped_data.csv`.

## Features
- Explicit exception handling for `HTTPError`, `ConnectionError`, `Timeout`, `RequestException`, missing HTML elements, and empty scraping results.
- UTF-8 encoding support so currency symbols (`£`) are preserved cleanly.
- Clear console output showing scraping start, HTTP status, total books scraped, first 5 records, and CSV save confirmation.
- Beginner-friendly, modular functions with descriptive comments.

## Project Structure
```text
CodeAlpha_WebScraping/
│
├── main.py
├── scraped_data.csv
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
```

## Installation Instructions
1. Clone or download the `CodeAlpha_WebScraping` repository and navigate into the project folder:
   ```bash
   cd CodeAlpha_WebScraping
   ```
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activate the virtual environment:
   - **Windows (PowerShell):**
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```
   - **Windows (CMD):**
     ```cmd
     .venv\Scripts\activate.bat
     ```
   - **macOS / Linux:**
     ```bash
     source .venv/bin/activate
     ```
4. Install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run
With your virtual environment activated, run:
```bash
python main.py
```

## Sample Output
```text
Starting Web Scraping...
--------------------------------------------------
Website Connection Status: HTTP 200
Successfully connected to the website.
Total books scraped: 20

First 5 scraped records:
--------------------------------------------------
                           Book Title Book Price Availability
                 A Light in the Attic     £51.77     In stock
                   Tipping the Velvet     £53.74     In stock
                           Soumission     £50.10     In stock
                        Sharp Objects     £47.82     In stock
Sapiens: A Brief History of Humankind     £54.23     In stock
--------------------------------------------------
CSV file saved successfully as 'scraped_data.csv'!
```

## Dataset Description
The generated `scraped_data.csv` file contains **20 rows** (representing the 20 books displayed on the homepage) and **3 columns**:

| Column Name | Data Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `Book Title` | String | Full title of the book | `A Light in the Attic` |
| `Book Price` | String | Listed price in GBP (`£`) | `£51.77` |
| `Availability` | String | Current stock availability | `In stock` |

## Conclusion
This project demonstrates the end-to-end process of automated data collection using Python: fetching live web pages with `requests`, extracting structured fields from HTML with `BeautifulSoup`, handling potential errors gracefully, and exporting a clean CSV dataset with `pandas` ready for downstream data analytics.
