import time
from selenium.webdriver.common.by import By

link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"


def test_guest_should_see_add_to_basket_button(browser):
    # Открываем страницу товара
    browser.get(link)
    # Раскомментируйте строку ниже для визуальной проверки языка (например, --language=fr)
    # time.sleep(30)

    # Проверяем наличие уникальной кнопки добавления товара в корзину
    add_to_basket_buttons = browser.find_elements(
        By.CSS_SELECTOR, "button.btn-add-to-basket"
    )
    assert len(add_to_basket_buttons) > 0, "Add to basket button is not found on the page"