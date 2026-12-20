from selenium import webdriver
from selenium.webdriver.common.by import By

EMAIL = "amal12@gmail.com"
PASSWORD = "12345"

driver = webdriver.Edge()
driver.get("https://automationexercise.com/login")

driver.find_element(By.CSS_SELECTOR, 'input[data-qa="login-email"]').send_keys(EMAIL)
driver.find_element(By.CSS_SELECTOR, 'input[data-qa="login-password"]').send_keys(PASSWORD)
driver.find_element(By.CSS_SELECTOR, 'button[data-qa="login-button"]').click()


logged_in_text = driver.find_element(By.XPATH, '//a[contains(., "Logged in as")]').text
assert "Logged in as" in logged_in_text
print("Test Passed")

driver.quit()