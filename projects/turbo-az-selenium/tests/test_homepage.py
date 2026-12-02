from urllib.parse import urlparse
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
