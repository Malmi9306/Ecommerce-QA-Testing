from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Edge()
driver.get("https://automationexercise.com/login")

email_box = driver.find_element(By.CSS_SELECTOR, 'input[data-qa="login-email"]')
email_box.send_keys("wrong@test.com")

password_box = driver.find_element(By.CSS_SELECTOR, 'input[data-qa="login-password"]')
password_box.send_keys("wrong123")

login_button = driver.find_element(By.CSS_SELECTOR, 'button[data-qa="login-button"]')
login_button.click()

error_message = driver.find_element(By.CSS_SELECTOR, ".login-form p").text
assert error_message == "Your email or password is incorrect!"
print("Test Passed")

driver.quit()