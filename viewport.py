from selenium import webdriver
import time
viewports=[(789,1024),(1024,789),(375,667)]
driver= webdriver.Chrome()
driver.get('https://www.google.com/')
#driver.set_window_size(789, 1024)
#time.sleep(5)

for width,height in viewports:
    driver.set_window_size(width, height)
    time.sleep(5)
driver.close()
