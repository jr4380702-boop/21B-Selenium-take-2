from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import requests
import json


def get_character_links(driver: webdriver.Chrome, link):
    driver.get(link)
    # wait for the 3rd table to exist
    WebDriverWait(driver, 5).until(EC.presence_of_element_located(
        (By.CSS_SELECTOR, "table:nth-of-type(3)")))
    # get all the links as selenium elements
    links = driver.find_elements(
        By.CSS_SELECTOR, "table:nth-of-type(3) a[href]")
    # convert the selenium elements into a list of links
    # use list comprehension to pull out just the links
    character_links = [link.get_attribute("href") for link in links]
    # print(character_links)
    return character_links


def validate_link(link):
    response = requests.head(link, allow_redirects=True, timeout=5)
    if response.status_code > 400:
        return False
    return True


def get_character_data(driver: webdriver.Chrome, link: str):
    driver.get(link)
    heading = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.TAG_NAME, "h1")))
    character_name = heading.text.split("'s Frame Data")[0]
    first_table_rows = driver.find_elements(
        By.CSS_SELECTOR, "table:nth-of-type(1) tbody tr")

    character_data = {}
    for row in first_table_rows:
        cells = row.find_elements(By.TAG_NAME, "td")
        character_data.update({cells[0].text.strip(): cells[1].text.strip()})
        character_data.update({cells[2].text.strip(): cells[3].text.strip()})

    return character_name, character_data


def build_character_json(output_json_filename = "smash_data.json"):
    driver = webdriver.Chrome()
    character_links = get_character_links(
        driver, "https://kuroganehammer.com/Ultimate")
    # iterate through our links:
    all_character_data = {}
    for link in character_links:
        if validate_link(link):
            result = get_character_data(driver, link)
            all_character_data.update({result[0]: result[1]})
        with open(output_json_filename, "w") as file:
            file.write(json.dumps(all_character_data))
        print(f"All data written to: {output_json_filename}")


if __name__ == "__main__":
    build_character_json()
 