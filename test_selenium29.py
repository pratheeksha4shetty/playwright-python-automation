import time
from selenium import webdriver
driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get(r"https://github.com/pratheeksha4shetty/playwright-python-automation")
driver.maximize_window()
time.sleep(2)