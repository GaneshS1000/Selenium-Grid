import traceback
import pytest
import time
from ParticipantsDummy import Participants
from test_ListParticipantsDummy import getBrowserOpt,getDriver
from pytest_csv_params.decorator import csv_params
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.level1
class TestWrapper():

    def test_Participants(self,getDriver):
        try:
            getDriver.get("https://www.google.com")
            time.sleep(2)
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