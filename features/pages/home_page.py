from pages.base_page import BasePage


class HomePage(BasePage):
    URL = "https://www.bbc.co.uk"

    def __init__(self, page):
        super().__init__(page)
        self.weather_link = page.get_by_role("link", name="Weather", exact=True).first
        self.aliases["weather link"] = self.weather_link