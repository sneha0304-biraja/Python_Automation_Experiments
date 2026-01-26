from idlelib.browser import browseable_extension_blocklist

from selenium import webdriver

browser=webdriver.Edge()
browser.get("https://www.selenium.dev/selenium-ide/docs/en/introduction/getting-started")
browser.maximize_window()
title=browser.title
print(title)

#we have locators by these names:
#-ID,Name,Class,CSS selector,Xpath,Partial link text,Link Text,Tagname

#we have elements by these names:
#-checkboxes,links,text fields

#Interaction with the elements:
#Text field-writing something on a text field
#checkbox-selecting the correct check box
#link-clicking on the link

#Assertion
#-Verify the fuctionality -verify that there is a button with login name in it
 