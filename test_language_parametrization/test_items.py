import pytest
from selenium.webdriver.common.by import By
import time 

@pytest.mark.parametrize("item_link", ["http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"])
def test_guest_should_see_add_to_basket_button(browser, item_link):
    browser.get(item_link)
    # пауза на 30 секунд для визуальной проверки языка страницы
    time.sleep(30)
    add_to_basket_btn = browser.find_elements(By.CSS_SELECTOR, ".btn-add-to-basket")
    assert len(add_to_basket_btn) > 0, "Кнопка 'Add to basket' не найдена на странице"
   
