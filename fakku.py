from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time
import os
import requests
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException

# Set the path to the Chrome driver executable
# Create a new Chrome browser instance with the specified path to chromedriver.exe
service = Service(executable_path="chromedriver.exe")
driver = webdriver.Chrome(service=service)

# Download the image to the "HighResTakeuchi" folder
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36',
    'Referer': 'https://comics.8muses.com/comics/picture/Fakku-Comics/Rakujin/Idol-Prison-Stage-of-Dreams/1'
}

url_array = [
    "https://comics.8muses.com/comics/picture/Fakku-Comics/Benimura-Karu/A-Kind-Sluts-Future/1",

]

for url in url_array:

    # Navigate to the URL
    driver.get(url)

    # Wait for the page to load
    driver.implicitly_wait(3)
    # Get the page number from the URL
    page_number = int(driver.current_url.split("/")[-1])
    print(f"Page number: {page_number}")

    #find author and work
    author_name = str(driver.current_url.split("/")[-3])
    #series_name = str(driver.current_url.split("/")[-2])
    work_name = str(driver.current_url.split("/")[-2])
    print(f"author name: {author_name}")
    print(f"work name: {work_name}")

    # Create a new folder called "___" if it doesn't already exist
    directory = f"fakkuFolder/{author_name}/{work_name}"
    if not os.path.exists(directory):
        os.makedirs(directory)

    # # Create a new folder called "___" if it doesn't already exist
    # directory = f"fakkuFolder/{author_name}/{series_name}/{work_name}"
    # if not os.path.exists(directory):
    #     os.makedirs(directory)

    num_images_downloaded = 1

    # Get the page number from the URL
    page_number = int(driver.current_url.split("/")[-1])
    print(f"Page number: {page_number}")

    # Get the URL of the image
    image = driver.find_element(By.CSS_SELECTOR, ".image")
    image_url = image.get_attribute("src")

    while True:
        # Download the image to the "HighResTakeuchi" folder
        req = requests.Request('GET', image_url, headers=headers)
        prepped_req = req.prepare()

        img_filename = f"{directory}/{work_name}_{num_images_downloaded}.jpg"

        with requests.Session() as session:
            try:
                response = session.send(prepped_req, timeout=5)
                response.raise_for_status()
                with open(img_filename, 'wb') as f:
                    f.write(response.content)
                num_images_downloaded += 1
            except requests.exceptions.HTTPError as e:
                print(f"HTTP error occurred: {e}")
            except requests.exceptions.Timeout as e:
                print(f"Timeout error occurred: {e}")
            except requests.exceptions.RequestException as e:
                print(f"Request error occurred: {e}")

        # Find the "next" button next to the image
        next_button = driver.find_element(By.CSS_SELECTOR, ".page-next")

        # Click the "next" button
        next_button.click()

        try:
            # Wait for the page to load
            WebDriverWait(driver, 10).until(EC.url_changes)

            # Get the URL of the image
            image = driver.find_element(By.CSS_SELECTOR, ".image")
            image_url = image.get_attribute("src")

            # Get the page number from the URL
            new_page_number = int(driver.current_url.split("/")[-1])
            print(f"Page number: {new_page_number}")

            # Check if the next page number is lower than the current page number
            if new_page_number < page_number:
                break

            page_number = new_page_number
        except TimeoutException:
            print("Timeout error occurred while waiting for the page to load.")
            break

    # Add a delay to make the request appear more like a human user
    time.sleep(1)

# Close the browser
driver.quit()