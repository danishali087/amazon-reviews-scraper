# Enable the proxy middleware
DOWNLOADER_MIDDLEWARES = {
    'scrapy.downloadermiddlewares.httpproxy.HttpProxyMiddleware': 1,
    'amazon_reviews_scraper.middlewares.CustomProxyMiddleware': 350,
}

# Set the Bright Data proxy
PROXY_URL = "http://brd-customer-hl_befcb7b3-zone-residential_proxy1_india:qjq70p2c8gbo@brd.superproxy.io:33335"

# Respect robots.txt but override if necessary
ROBOTSTXT_OBEY = False

# Set download delay to avoid overloading the server
DOWNLOAD_DELAY = 4
RANDOMIZE_DOWNLOAD_DELAY = True

# Retry failed requests
RETRY_ENABLED = True
RETRY_TIMES = 5
RETRY_HTTP_CODES = [500, 502, 503, 504, 408, 429]

# Output configuration
import datetime
FEEDS = {
    f'D:/output/reviews_{datetime.datetime.now().strftime("%Y%m%d_%H%M%S")}.csv': {
        'format': 'csv',
        'encoding': 'utf-8',
    },
}

# Logging configuration
LOG_LEVEL = 'INFO'
LOG_FILE = 'scrapy.log'
# Additional Configuration for User-Agent Rotation
USER_AGENT_LIST = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.1 Safari/605.1.15",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36",
]


# Additional Configuration for User-Agent Rotation
DOWNLOADER_MIDDLEWARES.update({
    'scrapy.downloadermiddlewares.useragent.UserAgentMiddleware': None,
    'scrapy_user_agents.middlewares.RandomUserAgentMiddleware': 400,
})