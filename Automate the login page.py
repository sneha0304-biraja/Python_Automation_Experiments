from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Edge()
driver.maximize_window()
username="standard_user"
password="secret_sauce"
login_url="https://www.saucedemo.com/"
driver.get(login_url)

user_field=driver.find_element(By.ID,"user-name")
password_field=driver.find_element(By.ID,"password")

user_field.send_keys(username)
password_field.send_keys(password)
login_button=driver.find_element(By.ID,"login-button")
assert not login_button.get_attribute('disabled')
login_button.click()
element=driver.find_element(By.CSS_SELECTOR,value='.app_logo')
assert element.text=='Swag Labs'

