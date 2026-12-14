import time
from selenium import webdriver
driver=webdriver.Chrome()
driver.get(r"https://www.python.org/")
time.sleep(2)
links=driver.find_elements("xpath","//a[starts-with(text(),'python')]")
print(len(links))
time.sleep(3)