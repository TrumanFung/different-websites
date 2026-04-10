import requests
from bs4 import BeautifulSoup
import os
import glob

def imagedown(base_url, url, folder):
    folder_path = os.path.join(os.getcwd(), folder)
    if not os.path.exists(folder_path):
        os.mkdir(folder_path)
    os.chdir(folder_path)

    downloaded_images = set()
    previous_url = ''
    skip_flag = False
    image_downloaded = False
    counter = 0

    while url and not skip_flag:
        r = requests.get(url)
        soup = BeautifulSoup(r.text, 'html.parser')
        images = soup.find_all('img')
        if url != previous_url:
            for image in images:
                if 'alt' in image.attrs:
                    name = image['alt']
                    if not name.startswith("post"):
                        link = image['src']
                        existing_images = glob.glob(os.path.join(os.getcwd(), name.replace(' ', '-').replace('/', '') + '.jpg'))
                        if existing_images:
                            print('Image name already exists. adding +1...')
                            counter += 1
                            with open(name.replace(' ', '-').replace('/', '') +'(' + str(counter) + ')'+ '.jpg', 'wb') as f:
                                im = requests.get(link)
                                f.write(im.content)
                                print('Writing: ', name)
                            downloaded_images.add(link)
                        elif link not in downloaded_images:
                            with open(name.replace(' ', '-').replace('/', '') + '.jpg', 'wb') as f:
                                im = requests.get(link)
                                f.write(im.content)
                                print('Writing: ', name)
                            downloaded_images.add(link)
            image_downloaded = True
            previous_url = url
        else:
            print("The current URL and previous URL are the same, stopping the code.")
            break

        # Find the link for the next page
        next_page_link = soup.find('a', {'class': 'next'})
        if next_page_link:
            url = base_url + next_page_link['href']
        else:
            url = None

        # Reset the skip flag if a new page is loaded
        skip_flag = False

imagedown('https://danbooru.donmai.us/', 'https://danbooru.donmai.us/posts/4037024?q=kosmos_beta', 'danbooru-kosmosBeta')