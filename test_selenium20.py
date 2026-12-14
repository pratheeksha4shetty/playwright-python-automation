import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
wait = WebDriverWait(driver, 10)
# Open date picker
wait.until(
    EC.element_to_be_clickable((By.ID, "txtDate"))
).click()
# Select year
year = wait.until(
    EC.visibility_of_element_located(
        (By.XPATH, "//select[contains(@class,'ui-datepicker-year')]")
    )
)
Select(year).select_by_value("2027")
# Select month
month = wait.until(
    EC.visibility_of_element_located(
        (By.XPATH, "//select[contains(@class,'ui-datepicker-month')]")
    )
)
Select(month).select_by_value("5")  # June (0-based)
# Select date
wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//a[@data-date='26']")
    )
).click()
time.sleep(3)
driver.quit()

