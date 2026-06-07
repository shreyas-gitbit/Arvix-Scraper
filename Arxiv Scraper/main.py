from playwright.sync_api import sync_playwright
from urllib.request import urlretrieve

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.set_default_timeout(20000)
    page.goto("https://arxiv.org/search/")

    page.get_by_placeholder("Search term...").fill("knowledge distillation")
    page.get_by_role("button", name="Search").nth(1).click()

    page.wait_for_selector(".arxiv-result")
    links = page.locator("xpath=//a[contains(@href, 'arxiv.org/pdf')]").all()
    
    for link in links:
        #print(link.get_attribute("href"))
        url = link.get_attribute("href")
        urlretrieve(url, "data/" + url[-5:] + ".pdf")
    
    browser.close()