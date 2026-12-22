from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://mbdatateach.github.io/site/")

    header = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "h1"))
    )
    print("Заголовок найден:", header.text)

    link = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "nav a, .menu-link, a[href]")
        )
    )

    current_url_before = driver.current_url
    link.click()

    new_header = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "h1, .page-title, .content-header")
        )
    )

    print("Новый URL:", driver.current_url)
    print("Тест пройден")

except Exception as e:
    print("Тест не пройден:", e)

finally:
    driver.quit()
