def test3():
    import time
    from selenium import webdriver
    driver=webdriver.Chrome()
    driver.get(r"https://www.flipkart.com/")
    driver.maximize_window()
    time.sleep(2)


def test4():
    import time
    from selenium import webdriver
    driver=webdriver.Chrome()
    driver.get(r"https://www.zomato.com/")
    driver.maximize_window()
    time.sleep(2)
    