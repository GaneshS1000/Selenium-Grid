import traceback
import pytest
import time
from ParticipantsDummy import Participants
from pytest_csv_params.decorator import csv_params
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import configparser
@pytest.fixture(scope="session")
def getBrowserOpt():
    config = configparser.ConfigParser()
    config.read("data.ini")
    config.sections()
    browser =  config.get("Browsers","Browser")
    return browser

@pytest.fixture(scope="session")
def getDriver(getBrowserOpt):
    global myOptions
    #myOptions = webdriver.ChromeOptions()
    print("Browser Name : ",getBrowserOpt)
    if getBrowserOpt == "Chrome":
        myOptions = webdriver.ChromeOptions()
    elif getBrowserOpt == "Edge":
        myOptions = webdriver.EdgeOptions()
    elif getBrowserOpt == "Firefox":
        myOptions = webdriver.FirefoxOptions()
    print(vars(myOptions))
    driver = webdriver.Remote(command_executor="http://127.0.0.1:4444",options=myOptions)
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.mark.level1
class TestWrapper():

    def test_Participants(self,getDriver):
        try:
            getDriver.get("https://www.amazon.in")
            time.sleep(5)
            return
            getDriver.get("https://mockexam1cpsat.agiletestingalliance.org/")
            P1 = Participants(getDriver)
            P1.clickOnCloseBtn()
            time.sleep(5)
            P1.clickOnPrimaryMenu()
            P1.clickOnListOfParticipants()
            P1.scrollDownToParticipants()
            P1.enterTheParticipantName("Ka")
            P1.searchForParticipant()
            P1.getParticipantDetails()
        except:
            traceback.print_exc()
            pytest.fail("Unknown Exception", pytrace=False)