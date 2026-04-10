import requests
from bs4 import BeautifulSoup
import os
import glob

def imagedown(base_url, url, folder):
    folder_path = os.path.join(os.getcwd(), folder)
    if not os.path.exists(folder_path):
        os.mkdir(folder_path)
    os.chdir(folder_path)

    image_counts = {}
    downloaded_images = set()
    skip_flag = False

    while url and not skip_flag:
        r = requests.get(url)
        soup = BeautifulSoup(r.text, 'html.parser')
        images = soup.find_all('img')
        for image in images:
            if 'alt' in image.attrs:
                name = image['alt']
                link = image['src']
                existing_images = glob.glob(os.path.join(os.getcwd(), name.replace(' ', '-').replace('/', '') + '.jpg'))
                if name in image_counts:
                    image_counts[name] += 1
                    if image_counts[name] > 10:
                        print('Skipping: ', name)
                        skip_flag = True
                        break
                elif existing_images:
                    print('Image name already exists. Skipping...')
                    skip_flag = True
                    break
                elif link not in downloaded_images:
                    with open(name.replace(' ', '-').replace('/', '') + '.jpg', 'wb') as f:
                        im = requests.get(link)
                        f.write(im.content)
                        print('Writing: ', name)
                    downloaded_images.add(link)
        else:
            # Find the link for the next page
            next_page_link = soup.find('a', {'class': 'next'})
            if next_page_link:
                url = base_url + next_page_link['href']
            else:
                url = None

            # Reset the skip flag if a new page is loaded
            skip_flag = False

imagedown('https://danbooru.donmai.us/','https://danbooru.donmai.us/posts/7256733?q=kosmos_beta+', 'danbooru-kosmosBeta')