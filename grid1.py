from selenium import webdriver
from selenium.webdriver import ChromeOptions
import time

options = ChromeOptions()
driver = webdriver.Remote(command_executor="http://127.0.0.1:4444/wd/hub",options=options)
driver.get("https://www.flipkart.com")
while True:
    time.sleep(10000)
#driver.quit()
