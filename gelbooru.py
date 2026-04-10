from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time
import os
from urllib.request import urlretrieve
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException
from PIL import Image
import requests
from urllib.parse import urlparse

# Create a new Chrome browser instance with the specified path to chromedriver.exe
service = Service(executable_path="chromedriver.exe")
driver = webdriver.Chrome(service=service)

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36',
    'Referer': 'https://gelbooru.com/index.php?page=post&s=view&id=9800471&tags=kosmos_beta'
}

url_array = [
    "https://gelbooru.com/index.php?page=post&s=view&id=9895171&tags=kosmos_beta"
]

for url in url_array:
    # Navigate to the URL
    driver.get(url)
    # Wait for the search results to load
    time.sleep(3)

    # Find the artist tag list
    artist_tag_list = driver.find_element(By.CSS_SELECTOR, "li.tag-type-artist")

    # Get the first anchor tag in the artist tag list
    anchor_tag = artist_tag_list.find_element(By.TAG_NAME, "a")

    # Get the artist name from the href attribute of the anchor tag
    artist_name = anchor_tag.get_attribute("href").split("=")[3]

    # Print the artist name
    print(artist_name)

        # Find the <span> element
    span_element = driver.find_element(By.CSS_SELECTOR, "span[style='color: #a0a0a0;']")

    # Get the text content of the <span> element
    post_count = span_element.text

    # Convert the post amount string to an integer
    artist_amount_int = int(post_count)

    # Print the title attribute of the span element
    print(artist_amount_int)

    # Create a new folder called "artist name" if it doesn't already exist
    directory = os.path.join("gelbooru Stuff", artist_name)
    if not os.path.exists(directory):
        os.makedirs(directory)

    # Get a list of all files and directories in the directory
    items = os.listdir(directory)

    #Print the number of items in the directory
    #print(f"There are {len(items)} items in the directory '{directory}'.")

    left_to_download = artist_amount_int - len(items)

    # Initialize a variable to store the current page URL
    current_url = driver.current_url

    #num_images_downloaded = {len(items)}

    # if  len(items) != 0:
    #     num_images_downloaded = {len(items)}
    #     print(f"\n{left_to_download} images need to be downloaded.")
        
    #     # Iterate through each remaining image on the page
    #     num_images_downloaded = len(items) + 1
    #     while left_to_download > 0:
    #         # Try to find the "View Original" button next to the image
    #         resize_link_element = driver.find_element(By.CSS_SELECTOR, "#resize-link")
    #             # Check if the "View Original" button exists
    #         if len(resize_link_element) > 0:
    #                 # Click the "View Original" button
    #                 resize_link_element[0].click()

    #                 # Wait for the new page to load
    #                 time.sleep(1)

    #                 # Get the URL of the image
    #                 image = driver.find_element(By.CSS_SELECTOR, "#image.fit-width")
    #                 image_url = image.get_attribute("src")

    #                 # Check if the image URL ends in .png or .jpg
    #                 parsed_url = urlparse(image_url)
    #                 file_extension = parsed_url.path.split('.')[-1]

    #                 # Download the image to the "HighResTakeuchi" folder
    #                 img_filename = f"{directory}/{artist_name}_{num_images_downloaded}.{file_extension}"
    #                 urlretrieve(image_url, img_filename)
    #                 num_images_downloaded += 1
    #                 left_to_download -= 1
    #                 print(left_to_download)
    #                 # Update the current URL variable
    #                 current_url = driver.current_url

    #                 # Find the "next" button next to the image
    #                 next_button = driver.find_element(By.CSS_SELECTOR, ".next")

    #                 # Click the "next" button
    #                 next_button.click()

    #                 # Wait for the new page to load
    #                 time.sleep(1)
    #         else:
    #             # Wait for the new page to load
    #             time.sleep(1)
    #             # Get the URL of the image
    #             try: 
    #                 resize_link_element = driver.find_element(By.CSS_SELECTOR, "#resize-link")
    #                 existingPic = True
    #             except:
    #                 print("Element does not exist")
    #                 existingPic = False
    #             if existingPic == True:
    #                 image_url = image.get_attribute("src")

    #                 # Check if the image URL ends in .png or .jpg
    #                 parsed_url = urlparse(image_url)
    #                 file_extension = parsed_url.path.split('.')[-1]

    #                 # Download the image to the "HighResTakeuchi" folder
    #                 img_filename = f"{directory}/{artist_name}_{num_images_downloaded}.{file_extension}"
    #                 urlretrieve(image_url, img_filename)
    #                 num_images_downloaded += 1
    #                 left_to_download -= 1
    #                 print(left_to_download)
    #                 # Update the current URL variable
    #                 current_url = driver.current_url

    #                 # Find the "next" button next to the image
    #                 next_button = driver.find_element(By.CSS_SELECTOR, ".next")

    #                 # Click the "next" button
    #                 next_button.click()

    #                 # Wait for the new page to load
    #                 time.sleep(1)
    #             elif existingPic == False:
    #                 # Update the current URL variable
    #                 current_url = driver.current_url

    #                 # Find the "next" button next to the image
    #                 next_button = driver.find_element(By.CSS_SELECTOR, ".next")

    #                 # Click the "next" button
    #                 next_button.click()
    # else:
    num_images_downloaded = 1
    # Loop until the URL of the page is the same as before
    while True:
        # Try to find the "View Original" button next to the image
        resize_link_element = driver.find_element(By.CSS_SELECTOR, "#resize-link")

        # Check if the "View Original" button exists
        if len(resize_link_element) > 0:
            # Click the "View Original" button
            resize_link_element[0].click()

            # Wait for the new page to load
            time.sleep(1)

            # Get the URL of the image
            image = driver.find_element(By.CSS_SELECTOR, "#image.fit-width")
            image_url = image.get_attribute("src")

            # Check if the image URL ends in .png or .jpg
            parsed_url = urlparse(image_url)
            file_extension = parsed_url.path.split('.')[-1]

            # Download the image to the "HighResTakeuchi" folder
            img_filename = f"{directory}/{artist_name}_{num_images_downloaded}.{file_extension}"
            urlretrieve(image_url, img_filename)
            num_images_downloaded += 1

            # Update the current URL variable
            current_url = driver.current_url

            # Find the "next" button next to the image
            next_button = driver.find_element(By.CSS_SELECTOR, ".next")

            # Click the "next" button
            next_button.click()

            # Wait for the new page to load
            time.sleep(1)

            # Check if the current URL is the same as the previous URL
            if current_url == driver.current_url:
                break
        elif len(resize_link_element) == 0:
            # Wait for the new page to load
            time.sleep(1)
            # Get the URL of the image
            try: 
                image = driver.find_element(By.CSS_SELECTOR, "#image.fit-width")
                existingPic = True
            except:
                print("Element does not exist")
                existingPic = False
            if existingPic == True:
                image = driver.find_element(By.CSS_SELECTOR, "#image.fit-width")
                image_url = image.get_attribute("src")

                # Check if the image URL ends in .png or .jpg
                parsed_url = urlparse(image_url)
                file_extension = parsed_url.path.split('.')[-1]

                # Download the image to the "HighResTakeuchi" folder
                img_filename = f"{directory}/{artist_name}_{num_images_downloaded}.{file_extension}"
                urlretrieve(image_url, img_filename)
                num_images_downloaded += 1

                # Update the current URL variable
                current_url = driver.current_url

                # Find the "next" button next to the image
                next_button = driver.find_element(By.CSS_SELECTOR, ".next")

                # Click the "next" button
                next_button.click()

                # Wait for the new page to load
                time.sleep(1)

                # Check if the current URL is the same as the previous URL
                if current_url == driver.current_url:
                    break
            elif existingPic == False:
                # Update the current URL variable
                current_url = driver.current_url

                # Find the "next" button next to the image
                next_button = driver.find_element(By.CSS_SELECTOR, ".next")

                # Click the "next" button
                next_button.click()

                # Wait for the new page to load
                time.sleep(1)

                # Check if the current URL is the same as the previous URL
                if current_url == driver.current_url:
                    break
# Close the browser
driver.quit()