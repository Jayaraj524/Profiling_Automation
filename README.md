Unique Biotech Company Profiling Automation

This tool automates the process of identifying whether a company is relevant, irrelevant, or a competitor to Unique Biotech. It collects company data from websites and processes it to help the sales and business development teams make faster, data-driven decisions. The output is saved in Excel/CSV files, making it easy for anyone to use, even without a coding background.

How It Works

The project has two main components:

Basic Scraper: Collects a list of companies along with their website links.

In-depth Scraper: Visits each company link and extracts detailed information such as company name, location, website, product categories, and profile.

Prerequisites

You need:

Python 3.8 or above installed (from python.org)

Google Chrome installed

ChromeDriver matching your Chrome version (download here)

The files Basic_Scraper.py and In_depth_Scraper.py (provided with this project)

requirements.txt file (provided with this project)

Installation

Open Command Prompt (Windows) or Terminal (Mac/Linux) in the project folder.

Install required Python libraries:

pip install -r requirements.txt


This will install Selenium, Pandas, and other dependencies.

Usage
1. Run the Basic Scraper

Navigate to the project folder in Command Prompt/Terminal:

cd path_to_project_folder


Run the script:

python Basic_Scraper.py


The scraper will open Chrome, collect all company links, and save the results to scraped_companies.csv.

2. Run the In-depth Scraper

Make sure scraped_companies.csv is present in the folder.

Run the script:

python In_depth_Scraper.py


The scraper will read all links from scraped_companies.csv, visit each company profile, and extract detailed information.

Results are saved automatically every 10 companies and finally in in_depth_company_details.csv.

Output Files

scraped_companies.csv: Contains the list of companies and their profile links.

in_depth_company_details.csv: Contains detailed information for each company, including Name, Location, Website, Product Categories, Profile, and Source Link.

Tips and Troubleshooting

Ensure a stable internet connection.

If Chrome doesn’t open or you get a ChromeDriver error, download the correct version and place it in the project folder.

If Chrome closes accidentally, restart the script; progress is saved every 10 companies.

Processing time depends on your internet speed and the number of companies.
