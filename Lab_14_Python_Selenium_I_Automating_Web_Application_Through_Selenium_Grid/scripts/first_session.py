import sys

from lab_config import BASE_URL, make_driver

url = sys.argv[1] if len(sys.argv) > 1 else BASE_URL

driver = make_driver()
try:
    caps = driver.capabilities
    print("Session ID   :", driver.session_id)
    print("Browser      :", caps["browserName"], caps["browserVersion"])
    driver.get(url + "/")
    print("Current URL  :", driver.current_url)
    print("Page title   :", driver.title)
    print("Login form in source:", 'id="login-form"' in driver.page_source)
    driver.save_screenshot("shots/login.png")
    print("Screenshot saved: shots/login.png")
finally:
    driver.quit()
    print("Session closed")
