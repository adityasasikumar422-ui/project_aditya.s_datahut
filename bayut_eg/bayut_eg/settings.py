BOT_NAME = "project"

SPIDER_MODULES = ["project.spiders"]
NEWSPIDER_MODULE = "project.spiders"

ROBOTSTXT_OBEY = True

CONCURRENT_REQUESTS = 8

DOWNLOAD_DELAY = 1

COOKIES_ENABLED = False

TELNETCONSOLE_ENABLED = False

DEFAULT_REQUEST_HEADERS = {
    "Accept":
        "text/html,application/xhtml+xml",
    "Accept-Language":
        "en"
}

DOWNLOADER_MIDDLEWARES = {
    "project.middlewares.ProjectDownloaderMiddleware": 543,
}

ITEM_PIPELINES = {
    "project.pipelines.ProjectPipeline": 300,
}

LOG_LEVEL = "INFO"

FEED_EXPORT_ENCODING = "utf-8"