from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Edge()
driver.get("https://automationexercise.com/products")

driver.find_element(By.ID, "search_product").send_keys("top")
driver.find_element(By.ID, "submit_search").click()

heading = driver.find_element(By.CSS_SELECTOR, ".features_items h2.title").text
assert "searched products" in heading.lower()
print("Test Passed")

driver.quit()