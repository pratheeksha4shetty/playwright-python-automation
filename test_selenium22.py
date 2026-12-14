# Default iframe
import time
from selenium import webdriver
driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoapps.qspiders.com/ui/frames?sublist=0")
time.sleep(3)
F=driver.find_element("xpath",'//iframe[@class="w-full-h-96"]')
driver.switch_to.frame(F)
driver.find_element("id","username").send_keys("pratheeksha")
time.sleep(3)
driver.find_element("id","password").send_keys("@Prathi0908")
time.sleep(3)
driver.find_element("id","submitButton").click()
time.sleep(3)

# Nested iframe
import time
from selenium import webdriver
driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoapps.qspiders.com/ui/frames/nested?sublist=1")
driver.implicitly_wait(5)
outer=driver.find_element("xpath",'//iframe[@class="w-full h-96"]')
driver.switch_to.frame(outer)
inner=driver.find_element("xpath",'//div[@class="form-container"][2]/iframe')
driver.switch_to.frame(inner)
driver.find_element("id","email").send_keys("pratheekshashetty84@gmail.com")
driver.find_element("id","password").send_keys("@Prathi0908")
driver.find_element("id","confirm-password").send_keys("@Prathi0908")
driver.find_element("id","submitButton").click()


# multiple iframe
import time
from selenium import webdriver
driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoapps.qspiders.com/ui/frames/multiple?sublist=2")
driver.implicitly_wait(10)
frame1=driver.find_element("xpath",'//div[@class="w-1/2"][1]/iframe')
driver.switch_to.frame(frame1)
driver.find_element("id","email").send_keys("pratheekshashetty84@gmail.com")
driver.find_element("id","password").send_keys("@Prathi0908")
driver.find_element("id","confirm-password").send_keys("@Prathi0908")
driver.switch_to.default_content()
frame2=driver.find_element("xpath",'//div[@class="w-1/2"][2]/iframe')
driver.switch_to.frame(frame2)
driver.find_element("id","username").send_keys("Pratheeksha")
driver.find_element("id","password").send_keys("@Prathi0908")

# Nested with multiple iframe
import time
from selenium import webdriver
driver=webdriver.Chrome()
driver.get("https://demoapps.qspiders.com/ui/frames/nestedwithMultiple?sublist=3")
driver.maximize_window()
driver.implicitly_wait(10)
outer=driver.find_element("xpath",'//div[@class="px-8 pt-8 rounded-xl"]/iframe')
driver.switch_to.frame(outer)
inner=driver.find_element("xpath",'//div[@class="form-container"][2]/iframe')
driver.switch_to.frame(inner)
inner1=driver.find_element("xpath",'//div[@class="form-group"][1]/iframe')
driver.switch_to.frame(inner1)
driver.find_element("id","email").send_keys("Admin@gmail.com")
driver.switch_to.parent_frame()
inner2=driver.find_element("xpath",'//div[@class="form-group"][2]/iframe')
driver.switch_to.frame(inner2)
driver.find_element("id","password").send_keys("Admin@123")
driver.switch_to.parent_frame()
inner3=driver.find_element("xpath",'//div[@class="form-group"][3]/iframe')
driver.switch_to.frame(inner3)
driver.find_element("id","confirm").send_keys("Admin@123")
driver.switch_to.frame(inner3)
driver.find_element("id","confirm").send_keys("Admin@123")
driver.switch_to.parent_frame()
inner4=driver.find_element("xpath",'//div[@class="form-group"][4]/iframe')
driver.switch_to.frame(inner4)
driver.find_element("id","submitButton").click()
time.sleep(3)