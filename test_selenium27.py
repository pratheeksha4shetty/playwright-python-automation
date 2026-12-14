# Broken frames
import time
import requests
from selenium import webdriver
driver=webdriver.Chrome()
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(2)
links=driver.find_elements("tag name","a")
url=[]
for i in links:
    if i.get_attribute("href")!=None:
        url+=[i.get_attribute("href")]
for i in url:
    response=requests.get(i)
    if response.status_code>=400:
        print(f"{i} is broken link")
    else:
        print(f"{i} is not broken link")
time.sleep(2)


# Broken images
import time
import requests
from selenium import webdriver
driver=webdriver.Chrome()
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(2)
images=driver.find_elements("tag name","img")
url=[]
for i in images:
    if i.get_attribute("src")!=None:
        url+=[i.get_attribute("src")]

for i in url:
    response=requests.get(i)
    if response.status_code>=400:
        print(f"{i} is broken image")
    else:
        print(f"{i} is not broken image")