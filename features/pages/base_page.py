from helpers.cookies import dismiss_cookie_banner


class BasePage:
    URL = "https://www.bbc.co.uk"

    def __init__(self, page):
        self.page = page
        self.header_content = page.locator("#header-content")
        self.page_header = page.locator("header").first
        self.main_content = page.locator("main")
        self.news_link = page.get_by_role("link", name="News", exact=True).first
        self.sport_link = page.get_by_role("link", name="Sport", exact=True).first
        self.weather_link = page.get_by_role("link", name="Weather", exact=True).first
        self.headline = self.main_content.get_by_role("heading").first
        self.more_menu_options = page.locator("#orbit-more-button")

        self.aliases = {
            "page header": self.page_header,
            "news link": self.news_link,
            "sport link": self.sport_link,
        }

    def open(self):
        dismiss_cookie_banner(self.page)
        self.page.goto(self.URL, wait_until="domcontentloaded")

    def element(self, alias):
        return self.aliases[alias]

    def click(self, alias):
        self.element(alias).click()

    def go_to_section(self, section):
        self.click(f"{section.lower()} link")

    def click_more_menu_option(self):
        self.more_menu_options.click()
         