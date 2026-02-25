BrowserStack Selenium Assignment – El País Scraper

Overview
This project demonstrates Selenium automation executed on BrowserStack Automate.
The script navigates the El País website (Spanish news outlet) and performs
web scraping, API integration, and text analysis.

Features
- Opens El País website
- Navigates to the Opinion section
- Scrapes the first 5 articles
- Extracts Spanish titles and content
- Downloads cover images (if available)
- Translates titles from Spanish to English using RapidAPI
- Identifies repeated words across translated titles
- Executes across 5 parallel browsers/devices on BrowserStack

Tech Stack
- Selenium WebDriver
- Python
- BrowserStack Automate
- RapidAPI (Google Translate API)
- Requests library

Cross-Browser Coverage
The solution runs in parallel on:
- Chrome (Windows)
- Firefox (Windows)
- Safari (macOS)
- Samsung Galaxy S22 (Android)
- iPhone 13 (iOS)

Security Note
Sensitive credentials such as BrowserStack keys and API keys are NOT stored
in source code. They are injected using environment variables.

How to Run

1. Set environment variables:

   Windows (Command Prompt):

   setx BROWSERSTACK_USERNAME your_username
   setx BROWSERSTACK_ACCESS_KEY your_access_key
   setx RAPID_API_KEY your_rapidapi_key

2. Restart terminal / IDE

3. Run the script:

   python browserstack_assignment.py