import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Edge()
driver.maximize_window()
username="standard_user"
password="secret_sauce"
login_url="https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
driver.get(login_url)
driver.minimize_window()
driver.find_element(By.CSS_SELECTOR,'.forgot password').click()
driver.back()
time.sleep(5)
driver.forward()
time.sleep(5)
driver.refresh()
time.close()
