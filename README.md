# 🕷️ Amazon Baby Diapers Reviews Scraper

> A production-ready web scraping project built with **Scrapy** to extract baby diaper product listings and customer reviews from **Amazon India (amazon.in)** — exported as structured Excel datasets for analysis.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Scrapy](https://img.shields.io/badge/Scrapy-Framework-green?style=for-the-badge&logo=scrapy)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-purple?style=for-the-badge&logo=pandas)
![Amazon](https://img.shields.io/badge/Source-Amazon.in-orange?style=for-the-badge&logo=amazon)
![Excel](https://img.shields.io/badge/Output-Excel%20%2F%20CSV-brightgreen?style=for-the-badge&logo=microsoft-excel)

---

## 📌 Project Overview

This project scrapes baby diaper data from **Amazon India** in two phases:

| Phase | Description | Output |
|-------|-------------|--------|
| 🛍️ **Phase 1** | Scrapy spider scrapes product listings — Brand, Price, Description | `Amazon_IN_babydiapers_Products.xlsx` |
| ⭐ **Phase 2** | Scrapy spider scrapes customer Reviews & Ratings per product | `Amazon_IN_babydiapers_reviews.xlsx` |
| 🔗 **Phase 3** | Both datasets merged into one final analysis-ready file | `product_list_amazonreview_data.xlsx` |

---

## ✨ Data Fields Scraped

### 🛍️ Product Data
- 🏷️ **Brand** — Diaper brand name (Pampers, Huggies, Himalaya, etc.)
- 💰 **Price** — Listed & discounted price
- 📝 **Description** — Product details and specifications
- 🔗 **Product URL** — Direct link to product page

### ⭐ Review Data
- ⭐ **Rating** — Star rating (1–5)
- 💬 **Review Text** — Full customer review content
- 👤 **Reviewer Name** — Name of the reviewer
- 📅 **Review Date** — Date of review submission
- ✅ **Verified Purchase** — Whether it's a verified purchase

---

## 📁 Project Structure

```
amazon_reviews_scraper/
├── amazon_reviews_scraper/          # Scrapy project folder
│   ├── spiders/
│   │   └── amazon_spider.py         # Main Scrapy spider
│   ├── items.py                     # Data field definitions
│   ├── middlewares.py               # Request/response middlewares
│   ├── pipelines.py                 # Data processing & export pipeline
│   └── settings.py                  # Scrapy project settings
├── scrapy.cfg                       # Scrapy configuration file
├── Amazon_IN_babydiapers_Products.xlsx   # Phase 1 — Product listings
├── Amazon_IN_babydiapers_reviews.xlsx    # Phase 2 — Reviews data
├── product_list_amazonreview_data.xlsx   # Phase 3 — Merged dataset
├── reviews_2025.xlsx                     # Latest reviews export
└── requirements.txt                      # Python dependencies
```

---

## ⚙️ Installation & Setup

### Prerequisites

- [Python 3.x](https://www.python.org/)
- pip (comes with Python)

### 1. Clone the Repository

```bash
git clone https://github.com/danishali087/amazon-reviews-scraper.git
cd amazon_reviews_scraper
```

### 2. Create Virtual Environment

```bash
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on Mac/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 How to Run

### Phase 1 — Scrape Product Listings

```bash
cd amazon_reviews_scraper
scrapy crawl amazon_spider -o Amazon_IN_babydiapers_Products.csv
```

### Phase 2 — Scrape Reviews

```bash
scrapy crawl amazon_reviews -o Amazon_IN_babydiapers_reviews.csv
```

### Phase 3 — Merge Data

```bash
python merge_data.py
```

---

## 📊 Output Datasets

| File | Description | Size |
|------|-------------|------|
| `Amazon_IN_babydiapers_Products.xlsx` | Product listings data | ~80 KB |
| `Amazon_IN_babydiapers_reviews.xlsx` | All customer reviews | ~8.8 MB |
| `product_list_amazonreview_data.xlsx` | Final merged dataset | ~1.4 MB |
| `reviews_2025.xlsx` | Latest reviews export | ~154 KB |

---

## 📦 Requirements

```
scrapy
pandas
openpyxl
requests
```

Install with:

```bash
pip install scrapy pandas openpyxl requests
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| **Scrapy** | Web crawling & data extraction |
| **Python** | Data processing & merging |
| **Pandas** | Data manipulation & Excel export |
| **OpenPyXL** | Excel file handling |

---

## ⚠️ Disclaimer

This project is for **educational and research purposes only**. Please review [Amazon's Terms of Service](https://www.amazon.in/gp/help/customer/display.html?nodeId=201909000) before use. Always scrape responsibly by:
- Respecting `robots.txt`
- Adding delays between requests
- Not overloading the server

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/my-feature`
3. Commit your changes: `git commit -m 'Add my feature'`
4. Push to the branch: `git push origin feature/my-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License**.

---

## 👤 Author

**Danish Ali**
- GitHub: [@danishali087](https://github.com/danishali087)

---

⭐ If you found this project useful, please give it a **star** on GitHub!
