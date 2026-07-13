# 🏠 Real Estate Property Web Scraper using Scrapy

## 📌 Project Overview

This project is a web scraper developed using the **Scrapy framework** to collect real estate property information from a property listing website. The scraper automatically crawls property listing pages, extracts detailed property information, cleans the data, and exports it into structured formats for further analysis.

The project demonstrates the use of Scrapy's crawling capabilities, item pipelines, middlewares, and project settings while following modular programming practices.

---

# 🎯 Objectives

- Crawl property listing pages automatically.
- Extract detailed information for each property.
- Clean and validate scraped data.
- Store the extracted data in CSV or JSON format.
- Build a scalable and maintainable Scrapy project.

---

# 📂 Project Structure

```
real_estate_scraper/
│
├── scrapy.cfg
│
├── real_estate_scraper/
│   ├── __init__.py
│   ├── items.py
│   ├── middlewares.py
│   ├── pipelines.py
│   ├── settings.py
│   └── spiders/
│       └── properties.py
│
├── output/
│   ├── properties.csv
│   └── properties.json
│
├── requirements.txt
└── README.md
```

---

# ⚙️ Technologies Used

- Python 3
- Scrapy
- XPath
- CSS Selectors
- JSON
- CSV
- Logging

---

# 🕷 Project Workflow

```
Website
     │
     ▼
Scrapy Spider
     │
     ▼
Extract Property Links
     │
     ▼
Visit Property Pages
     │
     ▼
Extract Property Details
     │
     ▼
Items
     │
     ▼
Pipeline
     │
     ▼
CSV / JSON Output
```

---

# 📄 Extracted Information

The scraper extracts information such as:

- Property URL
- Property Title
- Property Description
- Property Type
- Price
- Currency
- Bedrooms
- Bathrooms
- Furnished Status
- Location
- Broker Name
- Property Reference Number
- Amenities
- Property Images
- Ownership Status
- Completion Status

---

# ⚡ Features

- Automatic crawling
- Pagination support
- Data validation
- Error handling
- Logging
- Modular project structure
- CSV export
- JSON export

---

# 📁 File Description

## items.py

Defines the structure of scraped property data.

---

## spiders/properties.py

Contains the crawler logic.

Responsibilities:

- Visit listing pages
- Extract property URLs
- Follow property links
- Extract detailed property information
- Handle pagination

---

## pipelines.py

Responsible for:

- Cleaning scraped data
- Removing whitespace
- Validating fields
- Preparing data before export

---

## middlewares.py

Handles:

- Request processing
- Response processing
- Downloader middleware
- Spider middleware

---

## settings.py

Contains project configuration including:

- User Agent
- Download Delay
- Concurrent Requests
- Logging
- Pipelines
- Feed Export Encoding

---

# ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/adityasasikumar422-ui/project_aditya.s_datahut
```

Navigate to the project:

```bash
cd real_estate_scraper
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# 🚀 Running the Spider

Run the spider and export data to CSV:

```bash
scrapy crawl properties -O output/properties.csv
```

Export to JSON:

```bash
scrapy crawl properties -O output/properties.json
```

---

# 📊 Output

The scraper generates:

```
output/
├── properties.csv
└── properties.json
```

---

# 🛠 Error Handling

The scraper includes:

- Invalid URL handling
- Missing field handling
- Logging support
- Request retry mechanism
- Graceful exception handling

---

# 📈 Future Enhancements

- Database integration (MySQL/PostgreSQL)
- Proxy rotation
- User-Agent rotation
- CAPTCHA handling
- Incremental scraping
- Scheduling with Scrapyd
- Dashboard for scraped data

---

# 📚 Learning Outcomes

Through this project, the following concepts are demonstrated:

- Web scraping with Scrapy
- XPath and CSS Selectors
- Item Pipelines
- Spider Middleware
- Downloader Middleware
- Data Cleaning
- Modular Python Programming
- Structured Data Export

---

# 👨‍💻 Author

**Aditya S**

B.Tech – Electrical and Electronics Engineering

Python | Web Scraping | Data Analysis | Machine Learning

---

# 📜 License

This project is developed for educational purposes and demonstrates web scraping using the Scrapy framework. Please ensure that any scraping activity complies with the target website's Terms of Service and applicable laws.
