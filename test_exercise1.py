import random
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(10)

driver.get("https://ecs-qa.kloudship.com")
time.sleep(2)

driver.find_element(By.CSS_SELECTOR, "input[type='email'], input[name='email']").send_keys("kloudship.qa.automation@mailinator.com")
driver.find_element(By.CSS_SELECTOR, "input[type='password'], input[name='password']").send_keys("Password1")
driver.find_element(By.XPATH, "//button[@type='submit' or contains(., 'Login') or contains(., 'Sign in')]").click()
time.sleep(4)

pkg_card = driver.find_element(By.XPATH, "//*[contains(text(), 'Package types') or contains(text(), 'Package Types')]")
driver.execute_script("arguments[0].click();", pkg_card)
time.sleep(4)

add_btn = driver.find_element(By.XPATH, "//button[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'add package')]")
add_btn.click()
time.sleep(2)

name_box = driver.find_element(By.XPATH, "//div[contains(@fieldlabel, 'Name')]//input")
name_box.send_keys("Kushagra Kumar")

for field in ["Length", "Width", "Height", "Weight"]:
    box = driver.find_element(By.XPATH, f"//div[contains(@fieldlabel, '{field}')]//input")
    box.send_keys(Keys.CONTROL + "a")
    box.send_keys(Keys.BACKSPACE)
    box.send_keys(str(random.randint(1, 99)))

driver.find_element(By.XPATH, "//button[contains(., 'Save')]").click()
time.sleep(3)
print("Test Case 01: Package added")

qa_icon = driver.find_element(By.XPATH, "//*[contains(@class, 'MuiAvatar') or normalize-space(.)='QA']")
driver.execute_script("arguments[0].click();", qa_icon)
time.sleep(2)
driver.find_element(By.XPATH, "//li[@label='Logout']").click()
time.sleep(3)

driver.find_element(By.CSS_SELECTOR, "input[type='email'], input[name='email']").send_keys("kloudship.qa.automation@mailinator.com")
driver.find_element(By.CSS_SELECTOR, "input[type='password'], input[name='password']").send_keys("Password1")
driver.find_element(By.XPATH, "//button[@type='submit' or contains(., 'Login') or contains(., 'Sign in')]").click()
time.sleep(4)

pkg_card = driver.find_element(By.XPATH, "//*[contains(text(), 'Package types') or contains(text(), 'Package Types')]")
driver.execute_script("arguments[0].click();", pkg_card)
time.sleep(4)

date_clear = driver.find_elements(By.XPATH, "//*[contains(text(), 'Date:')]//*[name()='svg']")
if date_clear:
    date_clear[0].click()
    time.sleep(2)

row = driver.find_element(By.XPATH, "//tr[contains(., 'Kushagra Kumar')]")
icons = row.find_elements(By.XPATH, ".//button | .//*[name()='svg']")
icons[-1].click()
time.sleep(2)

driver.find_element(By.XPATH, "//li[@label='Delete']").click()
time.sleep(2)

confirm = driver.find_elements(By.XPATH, "//button[contains(., 'Delete') or contains(., 'Yes') or contains(., 'Confirm')]")
if confirm:
    confirm[-1].click()
    time.sleep(2)

print("Test Case 02: Package deleted")

qa_icon = driver.find_element(By.XPATH, "//*[contains(@class, 'MuiAvatar') or normalize-space(.)='QA']")
driver.execute_script("arguments[0].click();", qa_icon)
time.sleep(2)
driver.find_element(By.XPATH, "//li[@label='Logout']").click()
time.sleep(2)

driver.quit()
print("All tests done!")