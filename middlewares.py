import base64

class CustomProxyMiddleware:
    def process_request(self, request, spider):
        # Set the proxy for each request
        proxy_url = spider.settings.get('PROXY_URL')
        if proxy_url:
            request.meta['proxy'] = proxy_url
            # Optional: Add authentication headers if required
            user_pass = proxy_url.split('@')[0].split('//')[1]
            encoded_user_pass = base64.b64encode(user_pass.encode()).decode()
            request.headers['Proxy-Authorization'] = f'Basic {encoded_user_pass}'