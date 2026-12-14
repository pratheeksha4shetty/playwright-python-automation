# Handling HTML /Modal alerts:
import time
from selenium import webdriver
driver=webdriver.Chrome()
driver.get(r"https://demoapps.qspiders.com/ui/hidden?sublist=0")
driver.maximize_window()
time.sleep(2)
driver.find_element("xpath",'//button[text()="Add customer"]').click()
time.sleep(2)
driver.find_element("xpath",'//button[text()="cancel"]').click()
time.sleep(3)


# Javascript alerts
import time
from selenium import webdriver
driver=webdriver.Chrome()
driver.maximize_window()
driver.get(r"https://testautomationpractice.blogspot.com/")
time.sleep(3)
# simple alert
driver.find_element("id","alertbtn").click()
time.sleep(2)
a=driver.switch_to.alert
a.accept()
# confirmation alert
driver.find_element("id","confirmBtn").click()
time.sleep(2)
b=driver.switch_to.alert
b.dismiss()
time.sleep(3)
# prompt alert
driver.find_element("id","promptBtn").click()
time.sleep(2)
c=driver.switch_to.alert
c.send_keys("Pratheeksha")
c.accept()
time.sleep(3)


# Authentication popup
import time
from selenium import webdriver
driver=webdriver.Chrome()
driver.get(r"https://admin:admin@basic-auth-git-main-shashis-projects-4fa03ca5.vercel.app/")
driver.maximize_window()
time.sleep(3)


# Handling hidden division popups
import time
from selenium import webdriver
driver=webdriver.Chrome()
driver.get(r"https://www.redbus.in")
driver.maximize_window()
time.sleep(2)
# from
driver.find_element('xpath','//input[@id="scrinput"]').send_keys('beng')
time.sleep(2)
driver.find_element('xpath','//div[text()="Anand Rao Circle,Bengaluru"]').click()
# to
driver.find_element('xpath','//input[@id="destinput"]').send_keys('maha')
time.sleep(3)
driver.find_element('xpath','//div[text()="Mahabubnagar"]').click()