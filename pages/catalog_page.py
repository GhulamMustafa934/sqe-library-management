from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CatalogPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "http://127.0.0.1:5000"

    def open(self):
        self.driver.get(self.url)

    def add_book(self, title, isbn, author, copies):
        self.driver.find_element(By.ID, 'title-input').send_keys(title)
        self.driver.find_element(By.ID, 'isbn-input').send_keys(isbn)
        self.driver.find_element(By.ID, 'author-input').send_keys(author)
        self.driver.find_element(By.ID, 'copies-input').clear()
        self.driver.find_element(By.ID, 'copies-input').send_keys(str(copies))
        self.driver.find_element(By.ID, 'add-btn').click()

    def book_row_text(self, isbn):
        # Explicit wait for the row to appear
        wait = WebDriverWait(self.driver, 5)
        row = wait.until(EC.presence_of_element_located((By.ID, f'row-{isbn}')))
        return row.text

    def get_available_copies_display(self, isbn, expected_count=None):
        # Explicit wait for the copies column to be updated
        wait = WebDriverWait(self.driver, 5)
        
        # If we know what the new number should be, wait for the text to actually change
        if expected_count is not None:
            wait.until(EC.text_to_be_present_in_element((By.ID, f'copies-{isbn}'), str(expected_count)))
            
        copies_cell = self.driver.find_element(By.ID, f'copies-{isbn}')
        return copies_cell.text

    def borrow_book(self, isbn):
        # Wait for the row to appear first, then find the button and click it
        wait = WebDriverWait(self.driver, 5)
        row = wait.until(EC.presence_of_element_located((By.ID, f'row-{isbn}')))
        
        borrow_btn = row.find_element(By.TAG_NAME, "button")
        
        # Wait for the button to be clickable to avoid overlapping elements
        wait.until(EC.element_to_be_clickable(borrow_btn)).click()

    def get_error_message(self):
        wait = WebDriverWait(self.driver, 5)
        error_div = wait.until(EC.presence_of_element_located((By.ID, 'error-message')))
        return error_div.text