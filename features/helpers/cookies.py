import re


def dismiss_cookie_banner(page):
    """Reject optional cookies whenever the banner appears."""
    button = page.get_by_role(
        "button",
        name=re.compile(r"reject additional cookies|do not consent", re.I),
    ).first
    page.add_locator_handler(button, lambda: button.click())
