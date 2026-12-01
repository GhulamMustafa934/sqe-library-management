import pytest
import sys
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from pages.catalog_page import CatalogPage

@pytest.fixture(scope="module")
def driver():
    """Setup Chrome WebDriver in headless mode (Task 5)."""
    options = Options()
    options.add_argument('--headless=new')  # Task 5 requirement (no visible browser)
    options.add_argument('--window-size=1920,1080')
    
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

def test_journey_1_add_book(driver):
    """(1) Add a book and confirm it appears in the table."""
    page = CatalogPage(driver)
    page.open()
    
    page.add_book("Clean Code", "9780132350884", "R. Martin", 1)
    
    row_text = page.book_row_text("9780132350884")
    assert "Clean Code" in row_text
    assert "R. Martin" in row_text

def test_journey_2_borrow_book_decreases_copies(driver):
    """(2) Borrow a book and confirm the displayed available-copies count decreases correctly."""
    page = CatalogPage(driver)
    page.open()
    
    page.add_book("Refactoring", "1111111111111", "M. Fowler", 2)
    page.borrow_book("1111111111111")
    
    copies = page.get_available_copies_display("1111111111111", expected_count=1)
    assert copies == "1"

def test_journey_3_empty_title_validation(driver):
    """(3) Attempt to add a book with an empty title and confirm the UI shows a validation error."""
    page = CatalogPage(driver)
    page.open()
    
    # Try to add without a title
    page.add_book("", "2222222222222", "Unknown", 1)
    
    # Check for validation error (this happens immediately in JS, no API call)
    error = page.get_error_message()
    assert "Title cannot be empty" in error

def test_journey_4_no_copies_available(driver):
    """(4) Borrow the last available copy, then attempt to borrow it again and confirm UI blocks it."""
    page = CatalogPage(driver)
    page.open()
    
    # Add a new book with exactly 1 copy
    page.add_book("Domain-Driven Design", "3333333333333", "E. Evans", 1)
    
    # Borrow it once (should succeed)
    page.borrow_book("3333333333333")
    
    # Wait for the UI to update to 0 copies
    page.get_available_copies_display("3333333333333", expected_count=0)
    
    # Try to borrow it again (should fail and show API error)
    page.borrow_book("3333333333333")
    
    error = page.get_error_message()
    assert "no available copies" in error.lower()