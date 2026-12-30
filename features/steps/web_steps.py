import re
import allure
from behave import given, when, then
from features.pages.weather_page import WeatherPage
from features.pages.base_page import HomePage
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.news_page import NewsPage

@given('I open "{url}"')
def step_open(context, url):
    context.page.goto(url)

@then('the title is "{title}"')
def step_title(context, title):
    expect(context.page).to_have_title(title)

from pages.home_page import HomePage
from pages.news_page import NewsPage


@given("I am on the BBC home page")
def step_home(context):
    context.home_page = HomePage(context.page)
    context.home_page.open()

@then('the page title contains "{text}"')
def step_impl(context, text):
    expect(context.page).to_have_title(re.compile(re.escape(text)))  


@when('I go to the "{section}" section')
def step_news(context, section):
    context.home_page.go_to_section(section)

@when("I get the header text")
def step_get_header_text(context):
    context.header_text = context.home_page.header_content.inner_text()
    print(context.header_text)

@then('the header text contains "{text}"')
def step_header_contains(context, text):
    assert text in context.header_text, f"Got: {context.header_text!r}"


@then('the URL contains "{text}"')
def step_url(context, text):
    expect(context.page).to_have_url(re.compile(re.escape(text)))


@then("I see a news headline")
def step_headline(context):
    expect(context.page).to_have_url(re.compile(r"/news"))
    expect(NewsPage(context.page).headline).to_be_visible()

@when('I search for "{city}"')
def step_search_for_city(context, city):
    context.weather_page = WeatherPage(context.page)
    context.weather_page.search_for_city(city)

@when('click on "{city}" in the search results')
def step_click_city_in_search_results(context, city):
    context.weather_page.click_city_in_search_results(city)

@then('I see the weather for "{city}"')
def step_city_header(context, city):
    expect(context.weather_page.header_city_weather_page(city)).to_be_visible()

@when ('I click on "{city}" on the city map')
def step_click_city_on_map(context, city):
    context.weather_page = WeatherPage(context.page)
    context.weather_page.city_link(city).click()

@when('I click on the more menu option')
def step_click_more_menu_option(context):
    context.base_page.click_more_menu_option