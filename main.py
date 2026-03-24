import csv
import os
import time
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


URL = "https://www.selenium.dev/selenium/web/web-form.html"


def read_csv_data(filename: str) -> list[dict]:
    with open(filename, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def setup_driver():
    return webdriver.Chrome()


def fill_form(driver, row: dict):
    driver.find_element(By.NAME, "my-text").send_keys(row["name"])
    driver.find_element(By.NAME, "my-password").send_keys(row["email"])
    driver.find_element(By.NAME, "my-textarea").send_keys(row["message"])

    dropdown = Select(driver.find_element(By.NAME, "my-select"))
    dropdown.select_by_visible_text("Two")

    driver.find_element(By.CSS_SELECTOR, "button").click()


def save_results(results: list[dict]):
    with open("results.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)


def take_screenshot(driver, name):
    os.makedirs("screenshots", exist_ok=True)
    filename = f"screenshots/{name}_{int(time.time())}.png"
    driver.save_screenshot(filename)


def main():
    data = read_csv_data("input_data.csv")
    driver = setup_driver()

    results = []

    try:
        for i, row in enumerate(data, start=1):
            status = "success"
            error_message = ""

            try:
                driver.get(URL)
                fill_form(driver, row)

                print(f"✅ Submitted row {i}: {row['name']}")

            except Exception as e:
                status = "failed"
                error_message = str(e)

                print(f"❌ Failed row {i}: {row['name']}")
                take_screenshot(driver, row["name"])

            results.append({
                "name": row["name"],
                "email": row["email"],
                "message": row["message"],
                "status": status,
                "error": error_message,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })

            time.sleep(1)

        save_results(results)
        print("\n📄 Results saved to results.csv")

    finally:
        driver.quit()


if __name__ == "__main__":
    main()