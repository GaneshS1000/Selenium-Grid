import traceback
import pytest
import time
from pytest_csv_params.decorator import csv_params
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

myOptions = webdriver.FirefoxOptions()
print(vars(myOptions))
driver = webdriver.Remote(command_executor="http://127.0.0.1:4444",options=myOptions)
driver.maximize_window()
#driver.get("https://mockexam1cpsat.agiletestingalliance.org/")
@pytest.fixture
def getUrl():
    yield "https://mockexam1cpsat.agiletestingalliance.org/"
    driver.get("https://ndtv.com")

@pytest.mark.level0
@pytest.mark.level1
def test_Participants(getUrl):
    try:
        driver.get("https://www.google.com")
        time.sleep(2)
        driver.get(getUrl)
        #P1 = Participants(driver)
        #P1.clickOnCloseBtn()
        #time.sleep(120)
        '''P1.clickOnPrimaryMenu()
        P1.clickOnListOfParticipants()
        P1.scrollDownToParticipants()
        P1.enterTheParticipantName("Ka")
        P1.searchForParticipant()
        P1.getParticipantDetails()'''
    except:
        traceback.print_exc()
        pytest.fail("Unknown Exception", pytrace=False)