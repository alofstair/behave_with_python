from pages.base_page import BasePage


class WeatherPage(BasePage):
    URL = "https://www.bbc.co.uk/weather"

    def __init__(self, page):
        super().__init__(page)

        self.headline = page.get_by_role("main").get_by_role("heading").first
        self.search_input = page.locator("#ls-c-search__input-label")
        self.search_results_city = page.locator("li.ls-c-locations-list-item")
        self.weather_city = page.locator("#wr-location-name-id")
        self.city_links = page.locator("li a[data-location-type='fixed']")
        

    def search_for_city(self, city):
        self.search_input.fill(city)
        self.search_input.press("Enter")

    def click_city_in_search_results(self, city):
        city_link = self.search_results_city.get_by_text(city, exact=True)
        city_link.click()

    def header_city_weather_page(self, city):
        return self.weather_city.filter(has_text=city) 

    def city_link(self, city):
        return self.city_links.filter(
            has=self.page.get_by_text(city, exact=True)
        )

            
       
