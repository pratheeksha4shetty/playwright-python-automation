# Handling windows
import time
from selenium import webdriver
driver=webdriver.Chrome()
driver.get(r"https://testautomationpractice.blogspot.com/")
driver.implicitly_wait(4)
driver.find_element("xpath",'//button[text()="NewTab"]').click()
winids=driver.window_handles()
print(winids)
driver.switch_to.window(winids[1])
driver.find_element("xpath",'//input[@name="q"]').send_keys('selenium')
driver.find_element("xpath",'//input[@type="submit"]').click()
driver.switch_to.window(winids[0])
driver.close()
driver.switch_to.window(winids[1])
driver.refresh()