import allure
from playwright.sync_api import sync_playwright


def before_all(context):
    headed = context.config.userdata.getbool("headed")
    context.playwright = sync_playwright().start()
    context.browser = context.playwright.chromium.launch(
        headless=not headed,
        slow_mo=1000 if headed else 0,
    )


def before_scenario(context, scenario):
    context.browser_context = context.browser.new_context()
    context.page = context.browser_context.new_page()


def after_step(context, step):
    allure.attach(
        context.page.screenshot(full_page=True),
        name=f"{step.name} - {step.status.name}",
        attachment_type=allure.attachment_type.PNG,
    )


def after_scenario(context, scenario):
    context.browser_context.close()


def after_all(context):
    context.browser.close()
    context.playwright.stop()