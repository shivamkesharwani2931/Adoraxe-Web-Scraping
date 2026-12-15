# SearchIQS Web Scraper – Ashford, CT

## Project Overview

This project is developed as part of the Adoraxe Web Scraping Assessment.

The objective is to extract Land Records data from the SearchIQS Ashford, CT website using Python and BeautifulSoup.

**Website:** https://www.searchiqs.com/CTASH/

## Technologies Used

- Python
- Requests
- BeautifulSoup4
- lxml
- CSV

## Features

- Calculates the From Date dynamically as 80 days before the current date.
- Uses the current date as the To Date.
- Parses SearchIQS HTML result pages.
- Extracts the following fields:
  - Party 1
  - Party 2
  - Type
  - Book-Page
  - Date
  - Description
  - Additional Description
  - Related
- Handles multiple saved result pages.
- Exports extracted records into a CSV file.

## Project Structure

```text
Adoraxe-Web-Scraping/
│
├── debug/
│   ├── page1.html
│   └── page2.html
│
├── output/
│   └── searchiqs_records.csv
│
├── scraper.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Adoraxe-Web-Scraping
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows Git Bash:

```bash
source venv/Scripts/activate
```

For Windows Command Prompt:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## How to Run

Make sure the HTML result files are available inside the `debug` folder.

Run the scraper:

```bash
python scraper.py
```

The program will:

1. Calculate the dynamic date range.
2. Read the saved HTML result pages.
3. Extract the required Land Records fields.
4. Combine the records from all available input pages.
5. Export the extracted records to a CSV file.

## Output

The extracted records are saved here:

```text
output/searchiqs_records.csv
```

The CSV file contains all eight required fields.

## Important Notes

- The assignment requires execution through a US-based VPN.
- Dates are calculated dynamically rather than hardcoded.
- Selenium, Playwright, Puppeteer, and real-browser automation are not used.
- The current implementation parses locally saved HTML files. Direct automated website retrieval is still pending resolution of the HTTP 403 access restriction.

## Author

Developed as part of the Adoraxe Python Web Scraping Assessment.