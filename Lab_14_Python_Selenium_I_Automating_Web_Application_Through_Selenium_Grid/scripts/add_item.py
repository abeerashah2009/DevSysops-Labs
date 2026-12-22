from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from lab_config import BASE_URL, login, make_driver, reset_data

FLASH = (By.ID, "flash")

reset_data()
driver = make_driver()
wait = WebDriverWait(driver, 10)

try:
    login(driver)
    driver.get(f"{BASE_URL}/add")

    qty = driver.find_element(By.ID, "qty")
    print(f"Default qty value: {qty.get_attribute('value')}")

    # TODO 1: Enter item name
    driver.find_element(By.ID, "name").send_keys("Spare SSD 1TB")

    # TODO 2: Select category
    category = Select(driver.find_element(By.ID, "category"))
    print(f"Category options: {[o.text for o in category.options]}")
    category.select_by_visible_text("Hardware")
    print(f"Selected category: {category.first_selected_option.text}")

    # TODO 3: Set quantity
    qty.clear()
    qty.send_keys("10")

    # TODO 4: Ensure critical checkbox is selected
    crit = driver.find_element(By.ID, "critical")
    if not crit.is_selected():
        crit.click()
    print(f"Critical checked: {crit.is_selected()}")

    # TODO 5: Submit and wait for flash
    driver.find_element(By.ID, "save-btn").click()
    flash = wait.until(EC.visibility_of_element_located(FLASH))
    print(f"Flash: {flash.text}")

    # TODO 6: Verify created row
    rows = driver.find_elements(By.CSS_SELECTOR, "tr[data-sku='HW-101']")
    print(f"Row present for HW-101: {len(rows) == 1}")
    print(f"Item count text: {driver.find_element(By.ID, 'item-count').text}")

    print("--- negative case ---")

    # TODO 7: Submit empty form
    driver.get(f"{BASE_URL}/add")
    driver.find_element(By.ID, "save-btn").click()
    flash = wait.until(EC.visibility_of_element_located(FLASH))
    print(f"Flash: {flash.text}")
    print(f"Still on: {driver.current_url}")

finally:
    driver.quit()
