import scrapy


class ExampleSpider(scrapy.Spider):

    name = "example"

    start_urls = [
        "https://example.com"
    ]

    def parse(self, response):
        self.logger.info(f"Visited: {response.url}")

        # Example: iterate over links
        for href in response.css("a::attr(href)").getall():
            yield {
                "link": href
            }

        # Example: follow a "next" page if present
        next_page = response.css("a.next::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)