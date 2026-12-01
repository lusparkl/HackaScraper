from playwright.sync_api import sync_playwright
from urllib.parse import urljoin

def get_current_hackathons_links():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://dou.ua/calendar/tags/%D1%85%D0%B0%D0%BA%D0%B0%D1%82%D0%BE%D0%BD/")
        section = page.locator(".l-content-wrap")
        cards = section.locator(".b-postcard").all()
        
        links = []
        for card in cards:
            el = card.locator("a").first
            href = el.get_attribute("href")
            links.append(urljoin(page.url, href))

        print(links)

        
def get_hackathon_description(*, link: str):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(link)

        description = page.locator("article").text_content()
        print(description)
        return description if description else None

