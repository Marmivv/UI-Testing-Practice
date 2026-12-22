from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

#создаём переменную для браузера
driver = None

try:
    #запускаем браузер Chrome
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    #открываем главную страницу сайта
    driver.get("https://mbdatateach.github.io/site/")

    #проверяем, что заголовок страницы отображается
    header = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "h1"))
    )
    print("Заголовок найден:", header.text)

    #находим доступную для нажатия ссылку
    link = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "nav a, .menu-link, a[href]")
        )
    )

    #запоминаем адрес до перехода
    current_url_before = driver.current_url

    #нажимаем на ссылку
    link.click()

    #ожидаем появления заголовка новой страницы
    new_header = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "h1, .page-title, .content-header")
        )
    )

    #результат проверки
    print("Новый URL:", driver.current_url)
    print("Тест пройден")

except Exception as e:
    #сообщение, если во время теста возникла ошибка
    print("Тест не пройден:", type(e).__name__, e)

finally:
    #закрываем браузер, если он был запущен
    if driver is not None:
        driver.quit()
