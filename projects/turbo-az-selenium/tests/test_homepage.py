from urllib.parse import urlparse

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


def test_homepage_opens_on_configured_host(driver, base_url):
    page = BasePage(driver, base_url)
    page.open_homepage()
    assert page.document_is_ready(), "Document did not reach readyState=complete"
    expected_host = urlparse(base_url).hostname
    actual_host = urlparse(driver.current_url).hostname
    assert actual_host == expected_host, f"Expected {expected_host}, got {actual_host}"


def test_homepage_has_document_title(driver, base_url):
    page = BasePage(driver, base_url)
    page.open_homepage()
    assert page.document_is_ready()
    assert driver.title.strip(), "Homepage document title is empty"


def test_homepage_body_is_visible(driver, base_url):
    page = BasePage(driver, base_url)
    page.open_homepage()
    body = page.wait.until(EC.visibility_of_element_located((By.TAG_NAME, "body")))
    assert body.is_displayed(), "Homepage body is not visible"


def test_homepage_body_contains_text(driver, base_url):
    page = BasePage(driver, base_url)
    page.open_homepage()
    body = page.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    assert body.text.strip(), "Homepage body contains no visible text"


def test_homepage_contains_links_with_destinations(driver, base_url):
    page = BasePage(driver, base_url)
    page.open_homepage()
    page.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    links = [
        link for link in driver.find_elements(By.TAG_NAME, "a")
        if link.get_attribute("href")
    ]
    assert links, "Homepage contains no links with destinations"
