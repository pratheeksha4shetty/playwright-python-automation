
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
driver = webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.maximize_window()
ob = WebDriverWait(driver, timeout=30)
un_text = ob.until( EC.presence_of_element_located((By.NAME, "username")))
un_text.send_keys("Admin")
password = driver.find_element(By.NAME, "password")
password.send_keys("admin123")
driver.find_element(By.XPATH, "//button[@type='submit']").click()
admin = ob.until(EC.element_to_be_clickable((By.XPATH, "//a[@href='/web/index.php/admin/viewAdminModule']")))
admin.click()
time.sleep(4)
driver.quit()
