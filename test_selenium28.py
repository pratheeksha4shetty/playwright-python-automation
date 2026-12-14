import pytest
@pytest.mark.parametrize('un',['virat','Rohit','ABD'])
def test_one1(un):
    import time
    from selenium import webdriver
    driver=webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.get(r"https://testautomationpractice.blogspot.com/")
    driver.maximize_window()
    time.sleep(2)
    driver.find_element("id",'name').send_keys(un)
    time.sleep(2)
    driver.close()