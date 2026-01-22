from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 30)


driver.get("http://zenmonk-apps.zenmonk.tech/academic-teaching/attendance-control-app-develop")
driver.maximize_window()

main_window = driver.current_window_handle


wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//button[contains(.,'Google')]"))
).click()


wait.until(lambda d: len(d.window_handles) > 1)
driver.switch_to.window(
    [w for w in driver.window_handles if w != main_window][0]
)


wait.until(EC.visibility_of_element_located((By.ID, "identifierId"))) \
    .send_keys("zenmonk-admin-apps-user@zenmonk.tech")
driver.find_element(By.ID, "identifierNext").click()

wait.until(EC.visibility_of_element_located((By.NAME, "Passwd"))) \
    .send_keys("tU1XKchA7W1T6W2")
driver.find_element(By.ID, "passwordNext").click()

driver.switch_to.window(main_window)

wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".MuiTypography-root.MuiTypography-body1.MuiTypography-noWrap.mui-1e9m2wc")))
print("Successful Login")
time.sleep(4)

driver.quit()

