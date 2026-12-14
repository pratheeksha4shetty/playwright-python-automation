def test1():
    import time
    from selenium import webdriver
    driver=webdriver.Chrome()
    driver.get(r"https://testautomationpractice.blogspot.com/")
    driver.maximize_window()
    time.sleep(2)


def test2():
    import time 
    from selenium import webdriver
    driver=webdriver.Chrome()
    driver.get(r"https://www.amazon.com/")
    driver.maximize_window()
    time.sleep(2)