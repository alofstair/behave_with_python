from pages.base_page import BasePage


class NewsPage(BasePage):
    URL = "https://www.bbc.co.uk/news"

    def __init__(self, page):
        super().__init__(page)
        self.headline = page.get_by_role("main").get_by_role("heading").first
