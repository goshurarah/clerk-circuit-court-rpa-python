from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from logging import Logger


def _scrape_case_summary(data_table, logger: Logger):
    """Extract case summary attributes."""
    case_display_table_rows = data_table.find_elements(
        By.CSS_SELECTOR, ".caseDisplayTable.caseSummary table tr"
    )
    case_attributes = {}

    for row in case_display_table_rows:
        cells = [c.text.strip() for c in row.find_elements(By.TAG_NAME, "td")]
        pairs = zip(cells[0::2], cells[1::2])
        case_attributes.update({k: v for k, v in pairs if k and v})

    return case_attributes


def _scrape_linked_cases(data_table, logger: Logger):
    """Extract linked cases if table exists."""
    linked_cases = []
    try:
        linked_cases_table = data_table.find_element(
            By.CSS_SELECTOR, "#c_CaseLinksPanel table"
        )
        headers = [
            h.text.strip()
            for h in linked_cases_table.find_elements(By.CSS_SELECTOR, "thead td")
        ]
        linked_cases_rows = linked_cases_table.find_elements(
            By.CSS_SELECTOR, "tbody tr"
        )

        for row in linked_cases_rows:
            cells = [c.text.strip() for c in row.find_elements(By.TAG_NAME, "td")]
            case_data = dict(zip(headers, cells))
            if any(case_data.values()):  # skip empty rows
                linked_cases.append(case_data)

    except Exception:
        logger.info("No linked cases found.")

    return linked_cases


def _scrape_parties(data_table, logger: Logger):
    """Extract parties if table exists."""
    parties = []
    try:
        parties_table = data_table.find_element(
            By.CSS_SELECTOR, "#c_PartiesPanel table"
        )
        headers = [
            h.text.strip()
            for h in parties_table.find_elements(By.CSS_SELECTOR, "thead td")
        ]
        parties_rows = parties_table.find_elements(By.CSS_SELECTOR, "tbody tr")

        for row in parties_rows:
            cells = [c.text.strip() for c in row.find_elements(By.TAG_NAME, "td")]
            party_data = dict(zip(headers, cells))
            if any(party_data.values()):  # skip empty rows
                parties.append(party_data)

    except Exception:
        logger.info("No parties found.")

    return parties


def scrap_data(driver: WebDriver, logger: Logger):
    try:
        data_table = driver.find_elements(By.CSS_SELECTOR, ".caseInquireResult")[-2]
        case_name = data_table.find_element(
            By.CSS_SELECTOR, "h1:first-of-type"
        ).text.strip()

        case_summary = _scrape_case_summary(data_table, logger)
        linked_cases = _scrape_linked_cases(data_table, logger)
        parties = _scrape_parties(data_table, logger)

        return {
            "case": case_name,
            "case_summary": case_summary,
            "linked_cases": linked_cases,
            "parties": parties,
        }

    except Exception as e:
        logger.error(f"Failed to scrap case details: {e}")
        return None
