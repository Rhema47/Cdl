from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os
import requests

def fetchCartoon(url):
    '''Fetches cartoon name and all episode links from the sidebar, returns them in correct order (first episode first)'''
    options = webdriver.FirefoxOptions()
    options.add_argument("--headless")
    print(">> fetching cartoon data")
    print(">> running selenium in headless mode")
    
    driver = webdriver.Firefox(options=options)
    episode_links = []
    cartoon_name = ""
    
    try:
        driver.get(url)        
        wait = WebDriverWait(driver, 10)
        
        try:
            cartoon_element = wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div[3]/div/div/div[1]/div[1]/h1/div/a')))
            cartoon_name = cartoon_element.text.strip()

            unwanted_chars = ['\\', '/', ':', '"', '?', '<', '>', '|', '*', '+', '.', ',', ';', '=', '[', ']', '{', '}', '(', ')', '!', '@', '#', '$', '%', '^', '&']
            cartoon_path = cartoon_name
            for char in unwanted_chars:
                cartoon_path = cartoon_path.replace(char, '')
            cartoon_path = cartoon_path.replace(' ', '.')

            print(f">> found cartoon: {cartoon_name}")
        except:
            print(">> warning: could not extract cartoon name")

        img_url = driver.find_element(By.XPATH, "/html/body/div[3]/div/div/div[1]/div[2]/img").get_attribute("src")
        filename = cartoon_path+".jpg"
        img_path = os.path.join(f"{os.getcwd()}/cartoon_posters", filename)

        with open(img_path, "wb") as file:
            file.write(requests.get(img_url).content)
        print(f">> cartoon poster downloaded: {filename}")

        episode_list = wait.until(EC.presence_of_element_located((By.ID, "episodeList")))
        episode_anchors = episode_list.find_elements(By.CLASS_NAME, "dark-episode-item")

        for anchor in episode_anchors:
            try:
                href = anchor.get_attribute("href")
                if href:
                    episode_links.append(href)
            except:
                print(">> warning: could not extract link from episode item")

        episode_links.reverse()
        return cartoon_name, cartoon_path, episode_links
        
    except:
        print(">> error fetching episode links")
        return False
   
    finally:
        driver.quit()