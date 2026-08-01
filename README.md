# Local SEO Analyzer

## Overview

Local SEO Analyzer is a Python-based desktop application that analyzes the local SEO performance of a business. The application collects Google Business Profile information, performs website analysis, checks important Local SEO parameters, calculates an SEO score, and generates a detailed Excel report with recommendations.

---

## Features

- User-friendly GUI built using CustomTkinter
- Google Business Profile Analysis
  - Business Name
  - Rating
  - Total Reviews
  - Website
  - Phone Number
  - Address
  - Business Hours (if available)
  - Google Maps Link
- Website Analysis
  - HTTPS (SSL)
  - Meta Title
  - Meta Description
  - H1 Tag
  - Sitemap.xml
  - Robots.txt
  - Favicon
  - Contact Information
  - Google Maps Embedded
  - WhatsApp Button
- Local SEO Analysis
  - Location keyword in website
  - NAP (Name, Address, Phone)
  - Contact Page
  - Google Maps Embed
- SEO Score Calculation
- Automatic Excel Report Generation
- Recommendations for SEO Improvement

---

## Technologies Used

- Python 3
- Selenium
- WebDriver Manager
- Requests
- BeautifulSoup4
- OpenPyXL
- CustomTkinter

---

## Project Structure

```
LocalSEO/
│
├── analyzer.py
├── google_business.py
├── gui.py
├── main.py
├── report_generator.py
├── score_calculator.py
├── seo_checker.py
├── website_analyzer.py
├── requirements.txt
├── README.md
└── reports/
```

---

## Installation

Clone the repository

```bash
git clone <repository-link>
```

Move to the project folder

```bash
cd LocalSEO
```

Create a virtual environment

```bash
python3 -m venv venv
```

Activate the virtual environment

### macOS/Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

Install the required packages

```bash
pip install -r requirements.txt
```

---

## Running the Application

Run the GUI

```bash
python3 gui.py
```

---

## How It Works

1. Enter the Business Name, Business Category, Location, and Website (optional).
2. The application searches Google Maps and collects business information.
3. The website is analyzed for SEO parameters.
4. Local SEO checks are performed.
5. Individual scores are calculated.
6. A detailed Excel report is generated inside the `reports` folder.

---

## Output

The application generates an Excel report containing:

### Sheet 1
Business Information

### Sheet 2
SEO Audit Results

### Sheet 3
Recommendations

---

## Future Improvements

- Automatic business hours extraction
- Improved Google Maps scraping
- Advanced mobile-friendly testing
- PageSpeed Insights integration
- Google Business API integration
- PDF report generation

---

## Author

**Preksha Ganesh Kothari**

Second Year B.Tech Computer Science Engineering

D. Y. Patil International University, Pune