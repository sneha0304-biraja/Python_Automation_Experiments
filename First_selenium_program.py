from selenium import webdriver

browser=webdriver.Edge()
browser.get("https://www.selenium.dev/selenium-ide/docs/en/introduction/getting-started")
browser.maximize_window()
title=browser.title
print(title)
