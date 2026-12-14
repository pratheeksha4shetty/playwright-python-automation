
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
# Headless browser
ob = Options()
ob.add_argument("--headless=new")
driver = webdriver.Chrome(options=ob)
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(2)
links = driver.find_elements("tag name", "a")
print("Total links:", len(links))
driver.quit()
# Keep browser open after script execution
ob = Options()
ob.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=ob)
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(2)
links = driver.find_elements("tag name", "a")
print("Total links:", len(links))
