import pandas as pd
from datetime import datetime

class SaveToCSVPipeline:
    def open_spider(self, spider):
        self.data = []

    def process_item(self, item, spider):
        try:
            self.data.append(dict(item))
        except Exception as e:
            spider.logger.error(f"Error processing item: {e}")
        return item

    def close_spider(self, spider):
        try:
            df = pd.DataFrame(self.data)
            df.drop_duplicates(subset=['Review_Id'], inplace=True)  # Remove duplicates
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'amazon_reviews_{timestamp}.csv'  # Dynamic file name
            df.to_csv(filename, index=False)
            spider.logger.info(f"Reviews data saved to {filename}.")
        except Exception as e:
            spider.logger.error(f"Error saving data to CSV: {e}")


class AmazonReviewsScraperPipeline:
    def process_item(self, item, spider):
        return item