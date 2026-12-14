import time
from selenium import webdriver
from selenium.webdriver import ActionChains,Keys
from selenium.webdriver.common import keys
driver=webdriver.Chrome()
driver.get(r"https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(3)
ob=ActionChains(driver)
text_box=driver.find_element("id","name")
text_box.send_keys("selenium")
ob.key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
ob.key_down(Keys.CONTROL).send_keys("c").key_up(Keys.CONTROL).perform()
time.sleep(2)
ob.key_down(Keys.TAB).perform()
time.sleep(3)
ob.key_down(Keys.CONTROL).send_keys("v").key_up(Keys.CONTROL).perform()
time.sleep(3)
ob.key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
time.sleep(4)
ob.key_down(Keys.BACKSPACE).key_up(Keys.BACKSPACE).perform()
for i in range(1,7):
    ob.key_down(Keys.PAGE_DOWN).perform()
    time.sleep(3)

for i in range(1,7):
    ob.key_down(Keys.PAGE_UP).perform()
    time.sleep(2)