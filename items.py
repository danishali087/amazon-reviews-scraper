# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class AmazonReviewItem(scrapy.Item):
    # define the fields for your item here like:
    # name = scrapy.Field()
     Product_Id = scrapy.Field()
     Review_Id = scrapy.Field()
     rating = scrapy.Field()
     Title = scrapy.Field()
     review_date = scrapy.Field()
     Body = scrapy.Field()
    #Sentiment = scrapy.Field()
    #section = scrapy.Field()
    #higher_topic = scrapy.Field()
    #Granular_Topics = scrapy.Field()
     Source = scrapy.Field()
    #Sub_Brand = scrapy.Field()
     Full_review = scrapy.Field()
     review_type = scrapy.Field()
