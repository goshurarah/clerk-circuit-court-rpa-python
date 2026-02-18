from selenium.webdriver import Chrome
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException

import argparse

import time

from config import config
from screenshot import save_screenshot
from log_setup import setup_logger

logger = setup_logger()

from scraper import scrap_data
from file_utils import save_cases_to_csv


def login(driver: WebDriver):
    element = driver.find_element(By.XPATH, "//input[@value='Existing users']")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    element.click()

    wait = WebDriverWait(driver, 10)

    username = wait.until(
        EC.presence_of_element_located((By.XPATH, "//input[@id='c_UsernameTextBox']"))
    )
    username.send_keys(config.email)

    time.sleep(5)

    password = driver.find_element(By.XPATH, "//input[@id='c_PasswordTextBox']")
    password.send_keys(config.password)

    time.sleep(5)
    driver.find_element(By.XPATH, "//input[@value='Login to CORE']").click()

    logger.info("Login successful.")
    time.sleep(5)


def select_case_type(driver: WebDriver):
    time.sleep(5)
    try:
        wait = WebDriverWait(driver, 20)
        dropdown = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//select[contains(@name, 'c_CaseTypeDropDownList')]")
            )
        )
        select = Select(dropdown)
        select.select_by_value("406,638")
        time.sleep(5)

        button = driver.find_element(By.XPATH, "//input[@value='Begin Search']")
        driver.execute_script(
            "arguments[0].scrollIntoView({ behavior: 'smooth', block: 'center' });",
            button,
        )
        time.sleep(5)
        button.click()

        logger.info("Case type selected and search initiated.")
        time.sleep(5)
    except NoSuchElementException:
        logger.error("Dropdown or button not found. Please check the XPATHs.")


def parse_case_pages(driver: WebDriver, start: int = 1):
    data = []
    page = int(start)

    while True:
        wait = WebDriverWait(driver, 20)

        table_rows = wait.until(
            EC.presence_of_all_elements_located(
                (
                    By.XPATH,
                    "//table[@class='searchResultsTable']/tbody/tr/td/div[@class='searchResultItem_CaseNumber']",
                )
            )
        )

        current_page_cases = []
        try:
            for i, row in enumerate(table_rows[:25]):
                driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center'});", row
                )
                logger.info(f"Processing Page: {page}, Row: {i+1}")
                row.click()
                time.sleep(15)

                save_screenshot(driver, f"casedata_{page}_{i+1}")

                close = driver.find_elements(
                    By.XPATH,
                    "//span[@class='igtab_THTab igtab_THTabSel']/img[@class='igtab_THClose']",
                )

                # Scrap data here
                case_data = scrap_data(driver, logger)
                if case_data:
                    current_page_cases.append(case_data)
                    logger.info(case_data)

                close[-1].click()
        except Exception as e:
            logger.error(f"No table rows found. Ending loop. {e}")

        save_cases_to_csv(current_page_cases, f"data/cases_{page}.csv")
        data.extend(current_page_cases)

        try:
            next_button = driver.find_element(By.XPATH, "//input[@value='>']")
            if not next_button.is_enabled():
                logger.info("Next button is disabled. Ending loop.")

            driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});", next_button
            )
            next_button.click()
            logger.info(
                "Clicked 'Next' button to load more results. Waiting for 15 seconds..."
            )

            time.sleep(20)
            page += 1

        except Exception as e:
            logger.error(f"No 'Next' button found. Ending loop. {e}")
            break

    return data


def move_to_page(driver: WebDriver, page: int = 1):
    input = driver.find_element(
        By.CSS_SELECTOR, ".searchResultsControl_Page #c_PageJumpTextBox2"
    )

    input.clear()
    input.send_keys(str(page))
    input.send_keys(Keys.ENTER)

    time.sleep(15)


def create_driver() -> WebDriver:
    options = Options()
    options.add_argument("--incognito")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--start-maximized")

    driver = Chrome(options=options)
    driver.set_window_size(1920, 1080)
    driver.maximize_window()

    return driver


def configure_args():
    parser = argparse.ArgumentParser(prog="Duval Clerk RPA")
    parser.add_argument("--start", help="Set starting page of search result")
    return parser.parse_args()


def main():
    args = configure_args()

    driver = create_driver()

    driver.get("https://core.duvalclerk.com")
    time.sleep(5)

    login(driver)
    select_case_type(driver)

    if args.start:
        move_to_page(driver, args.start)

    data = parse_case_pages(driver, args.start or 1)
    save_cases_to_csv(data)


if __name__ == "__main__":
    main()
