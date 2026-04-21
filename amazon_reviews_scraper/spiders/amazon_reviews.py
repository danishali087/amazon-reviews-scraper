import scrapy 
from datetime import datetime
import logging
import csv
import os
from urllib.parse import urlparse

class AmazonReviewsSpider(scrapy.Spider):
    name = "amazon_reviews"
    allowed_domains = ["amazon.in"]

    # Initialize a set to track seen review IDs
    seen_review_ids_file = "seen_review_ids.txt"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Load seen review IDs from file
        self.seen_review_ids = set()
        if os.path.exists(self.seen_review_ids_file):
            with open(self.seen_review_ids_file, "r", encoding="utf-8") as f:
                self.seen_review_ids = set(line.strip() for line in f)
        else:
            self.seen_review_ids = set()

    def is_valid_url(self, url):
        try:
            result = urlparse(url)
            return all([result.scheme, result.netloc])
        except ValueError:
            return False

    def start_requests(self):
        # Path to your product CSV file
        product_csv_path = r"D:\amazon_reviews_scraper_11\productdatatest1.csv"

        # Open the CSV file and skip the header row
        with open(product_csv_path, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Skip empty rows
                if not any(row.values()):
                    logging.warning(f"Skipping empty row: {row}")

                    continue

                required_fields = ["Product Id", "Product Name","Price","Rating" "URL", "Brand"]
                if not all(field in row for field in required_fields):
                    logging.error(f"Missing required fields in row: {row}")
                    continue

                product_id = row["Product Id"]
                product_name = row["Product Name"]
                url = row["URL"]
                price = row["Price"]
                rating = row["Rating"]
                brand = row["Brand"]

                # Validate URL
                if not self.is_valid_url(url):
                    logging.error(f"Invalid URL: {url}")
                    continue

                yield scrapy.Request(
                    url=url,
                    callback=self.parse_reviews,
                    meta={
                        "product_id": product_id,
                        "product_name": product_name,
                        #"price": price,
                        #"rating": rating,
                        "brand": brand,
                    },
                    headers={
                        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
                    },
                    dont_filter=True,
                )

    def parse_reviews(self, response):
        logging.info(f"Processing response for URL: {response.url}")

        product_id = response.meta["product_id"]
        product_name = response.meta["product_name"]
        price = response.meta["price"]
        rating = response.meta["rating"]
        brand = response.meta["brand"]

        logging.info(f"Parsing reviews for product ID: {product_id}")

        # Extract review blocks
        reviews = response.css("li[data-hook='review']")
        for review in reviews:
            review_id = review.attrib.get("id", "").strip() or "N/A"

            # Skip if the review ID has already been processed
            if review_id in self.seen_review_ids:
                continue

            # Add the review ID to the set of seen IDs
            self.seen_review_ids.add(review_id)

            # Extract review details
            review_title = review.css("a[data-hook='review-title'] > span::text").get(default="").strip() or "N/A"
            review_date = review.css("span[data-hook='review-date']::text").get(default="").strip() or "N/A"
            review_body = review.css("span[data-hook='review-body'] *::text").getall()
            review_body = "\n".join([text.strip() for text in review_body if text.strip()]) or "N/A"
            full_review = review.css("span[data-hook='review-body']").get(default="").strip() or "N/A"
            rating = review.css("i[data-hook='review-star-rating'] span::text").get(default="").strip() or "N/A"

            # Clean review date
            try:
                review_date = datetime.strptime(review_date, "Reviewed in India on %d %B %Y").strftime("%Y-%m-%d")
            except ValueError:
                logging.warning(f"Invalid review date: {review_date}")
                review_date = None

            # Log review details for debugging
            logging.info(f"Processing review ID: {review_id}, Title: {review_title}, Date: {review_date}")

            # Filter reviews for the year 2025
            if review_date and review_date.startswith("2025"):
                yield {
                    "review_id": review_id,
                    "review_title": review_title,
                    "review_date": review_date,
                    "review_body": review_body,
                    "full_review": full_review,
                    "star_rating": rating,
                    "source": "Amazon.in",
                    "brand": brand,
                    "product_id": product_id,
                    "product_name": product_name,
                    "price": price,
                }

        # Handle pagination
        next_page = response.css("li.a-last a::attr(href)").get()
        if next_page:
            next_page_url = response.urljoin(next_page)
            yield scrapy.Request(
                url=next_page_url,
                callback=self.parse_reviews,
                meta=response.meta,
                headers={
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
                },
            )
        else:
            logging.info("No more pages to scrape.")

    def closed(self, reason):
        # Save seen review IDs to file
        with open(self.seen_review_ids_file, "w", encoding="utf-8") as f:
            for review_id in self.seen_review_ids:
                f.write(f"{review_id}\n")