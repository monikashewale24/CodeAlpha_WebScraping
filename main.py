"""
CodeAlpha Data Analytics Internship - Task 1: Web Scraping
A beginner-friendly script to scrape book details from books.toscrape.com
and save the results into a CSV file using Requests, BeautifulSoup, and Pandas.
"""

import pandas as pd
import requests
from bs4 import BeautifulSoup

# Target website URL
URL = "https://books.toscrape.com/"
OUTPUT_FILE = "scraped_data.csv"


def connect_to_website(url):
    """Connect to the target website and return the HTML content if successful."""
    try:
        # Send a GET request to the website with a timeout of 10 seconds
        response = requests.get(url, timeout=10)

        # Print the HTTP response status code
        print(f"Website Connection Status: HTTP {response.status_code}")

        # Raise an HTTPError for bad responses (4xx or 5xx status codes)
        response.raise_for_status()

        # Ensure UTF-8 encoding so currency symbols like £ display properly
        response.encoding = "utf-8"
        print("Successfully connected to the website.")
        return response.text

    except requests.exceptions.HTTPError as error:
        print(f"HTTP Error: The server returned an error status ({error}).")
    except requests.exceptions.ConnectionError:
        print("Connection Error: Could not connect to the website. Check your internet connection.")
    except requests.exceptions.Timeout:
        print("Timeout Error: The request took too long to respond.")
    except requests.exceptions.RequestException as error:
        print(f"An error occurred while connecting to the website: {error}")

    return None


def extract_book_data(html_content):
    """Parse HTML content using BeautifulSoup and extract book details."""
    # Parse the HTML using BeautifulSoup
    soup = BeautifulSoup(html_content, "html.parser")

    # Find all book containers on the page
    book_cards = soup.find_all("article", class_="product_pod")

    if not book_cards:
        print("Warning: No book containers found in the HTML.")
        return []

    # List to store extracted book records
    books_list = []

    # Loop through each book container and extract Title, Price, and Availability
    for book in book_cards:
        # Safely extract book title from the <a> tag's 'title' attribute inside <h3>
        h3_tag = book.find("h3")
        title_tag = h3_tag.find("a") if h3_tag else None
        title = title_tag["title"].strip() if title_tag and title_tag.has_attr("title") else "N/A"

        # Extract book price from <p class="price_color">
        price_tag = book.find("p", class_="price_color")
        price = price_tag.get_text(strip=True) if price_tag else "N/A"

        # Extract availability from <p class="instock availability">
        availability_tag = book.find("p", class_="instock availability")
        availability = availability_tag.get_text(strip=True) if availability_tag else "N/A"

        # Append the book dictionary to our list
        books_list.append({
            "Book Title": title,
            "Book Price": price,
            "Availability": availability,
        })

    return books_list


def save_to_csv(books_list, filename):
    """Convert the list of books into a Pandas DataFrame and save to a CSV file."""
    try:
        # Convert the Python list of dictionaries into a Pandas DataFrame
        df = pd.DataFrame(books_list)

        # Save the DataFrame to a CSV file without row index numbers
        df.to_csv(filename, index=False, encoding="utf-8-sig")

        return df
    except Exception as error:
        print(f"Error saving data to CSV: {error}")
        return None


def main():
    """Main function to run the web scraping workflow."""
    print("Starting Web Scraping...")
    print("-" * 50)

    # Step 1: Connect to the website
    html_content = connect_to_website(URL)
    if html_content is None:
        print("Scraping stopped due to connection failure.")
        return

    # Step 2: Extract book information
    books_list = extract_book_data(html_content)
    print(f"Total books scraped: {len(books_list)}")

    if not books_list:
        print("No books were found on the page.")
        return

    # Step 3: Store in DataFrame and save to CSV
    df = save_to_csv(books_list, OUTPUT_FILE)

    if df is not None:
        print("\nFirst 5 scraped records:")
        print("-" * 50)
        print(df.head(5).to_string(index=False))
        print("-" * 50)
        print(f"CSV file saved successfully as '{OUTPUT_FILE}'!")


if __name__ == "__main__":
    main()
