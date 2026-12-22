from selenium.webdriver.common.by import By

from lab_config import BASE_URL, login, make_driver, reset_data

reset_data()
driver = make_driver()
try:
    login(driver)

    # TODO 1: By.ID
    user = driver.find_element(By.ID, "current-user").text
    print(f"Logged in as: {user}")

    # TODO 2: By.CSS_SELECTOR
    rows = driver.find_elements(By.CSS_SELECTOR, "#inventory-table tbody tr")
    print(f"Rows found: {len(rows)}")

    total = 0
    for row in rows:
        # TODO 3: data-sku attribute
        sku = row.get_attribute("data-sku")

        # TODO 4: By.TAG_NAME
        cells = [td.text for td in row.find_elements(By.TAG_NAME, "td")[:5]]
        assert sku == cells[0], "data-sku attribute must match first cell"
        total += int(cells[3])
        print(" | ".join(cells))

    # TODO 5: By.XPATH
    critical = driver.find_elements(
        By.XPATH,
        "//table[@id='inventory-table']//tr[contains(@class,'critical')]"
    )
    print(f"Critical items: {len(critical)}")
    print(f"Total units: {total}")

    # TODO 6: By.CSS_SELECTOR
    nav = [a.text for a in driver.find_elements(By.CSS_SELECTOR, "#main-nav a")]
    print(f"Nav links: {nav}")

    # TODO 7: By.LINK_TEXT
    add_href = driver.find_element(
        By.LINK_TEXT, "Add item"
    ).get_attribute("href")
    print(f"Add item href: {add_href}")

    # TODO 8: By.PARTIAL_LINK_TEXT
    partial = driver.find_element(By.PARTIAL_LINK_TEXT, "Log").text
    print(f"Partial link match: {partial}")

    # TODO 9: By.NAME
    driver.get(f"{BASE_URL}/add")
    default_qty = driver.find_element(By.NAME, "qty").get_attribute("value")
    print(f"Default qty (By.NAME): {default_qty}")
finally:
    driver.quit()
