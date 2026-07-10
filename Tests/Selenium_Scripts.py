from selenium import webdriver
driver = webdriver.Chrome()
driver.get("https://www.selenium.dev")
driver.maximize_window()
driver.implicitly_wait(10)
print(driver.title)
print("Hello world-Title of Selenium:",driver.title)git