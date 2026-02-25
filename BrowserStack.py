from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from collections import Counter
from threading import Thread
import requests
import time
import re
import os

USERNAME = os.getenv("BROWSERSTACK_USERNAME")
ACCESS_KEY = os.getenv("BROWSERSTACK_ACCESS_KEY")
RAPID_API_KEY = os.getenv("RAPID_API_KEY")

if not os.path.exists("images"):
    os.makedirs("images")

def run_test(capabilities):

    options = Options()
    for key, value in capabilities.items():
        options.set_capability(key, value)

    driver = webdriver.Remote(
        command_executor=f"https://{USERNAME}:{ACCESS_KEY}@hub.browserstack.com/wd/hub",
        options=options
    )

    driver.get("https://elpais.com/")
    time.sleep(3)

    try:
        driver.find_element(By.ID, "didomi-notice-agree-button").click()
        time.sleep(1)
    except:
        pass

    driver.find_element(By.XPATH, "//a[contains(@href,'opinion')]").click()
    time.sleep(3)

    articles = driver.find_elements(By.CSS_SELECTOR, "article a")

    links = []
    for a in articles:
        href = a.get_attribute("href")
        if href and href not in links:
            links.append(href)
        if len(links) == 5:
            break

    titles_es = []
    titles_en = []

    for i in range(5):

        driver.get(links[i])
        time.sleep(2)

        try:
            title = driver.find_element(By.CSS_SELECTOR, "h1").text
        except:
            title = "not found"

        try:
            content = driver.find_element(By.CSS_SELECTOR, "article").text
        except:
            content = "not found"

        print("\nTitle (Spanish):", title)
        print("\nContent:", content[:200])

        titles_es.append(title)

        try:
            images = driver.find_elements(By.CSS_SELECTOR, "img")

            for img in images:
                src = img.get_attribute("src")

                if src and "imagenes.elpais.com" in src:
                    data = requests.get(src, timeout=5).content

                    file_path = f"images/article_{i+1}.jpg"
                    with open(file_path, "wb") as f:
                        f.write(data)

                    print("Cover image saved:", file_path)
                    break

        except:
            print("No cover image")

    def translate(text):

        url = "https://google-translate113.p.rapidapi.com/api/v1/translator/text"

        payload = {
            "from": "es",
            "to": "en",
            "text": text
        }

        headers = {
            "Content-Type": "application/json",
            "x-rapidapi-host": "google-translate113.p.rapidapi.com",
            "x-rapidapi-key": RAPID_API_KEY
        }

        try:
            response = requests.post(url, json=payload, headers=headers)
            data = response.json()

            if "trans" in data:
                return data["trans"]

            if "data" in data:
                return data["data"]

            return "translation failed"

        except:
            return "translation failed"

    print("\nTranslated Titles:")

    for t in titles_es:
        en = translate(t)
        titles_en.append(en)
        print(en)

    words = []
    for t in titles_en:
        w = re.findall(r"\b\w+\b", t.lower())
        words.extend(w)

    counts = Counter(words)

    print("\nRepeated Words (>2):")

    for k, v in counts.items():
        if v > 2:
            print(k, v)

    print("Finished on:", capabilities["browserName"])

    driver.quit()


caps1 = {
    "browserName": "Chrome",
    "browserVersion": "latest",
    "bstack:options": {
        "os": "Windows",
        "osVersion": "11",
        "sessionName": "ElPais Chrome Test"
    }
}

caps2 = {
    "browserName": "Firefox",
    "browserVersion": "latest",
    "bstack:options": {
        "os": "Windows",
        "osVersion": "11",
        "sessionName": "ElPais Firefox Test"
    }
}

caps3 = {
    "browserName": "Safari",
    "browserVersion": "latest",
    "bstack:options": {
        "os": "OS X",
        "osVersion": "Ventura",
        "sessionName": "ElPais Safari Test"
    }
}

caps4 = {
    "browserName": "Chrome",
    "bstack:options": {
        "deviceName": "Samsung Galaxy S22",
        "osVersion": "12",
        "sessionName": "ElPais Android Test"
    }
}

caps5 = {
    "browserName": "Safari",
    "bstack:options": {
        "deviceName": "iPhone 13",
        "osVersion": "15",
        "sessionName": "ElPais iPhone Test"
    }
}

threads = [
    Thread(target=run_test, args=(caps1,)),
    Thread(target=run_test, args=(caps2,)),
    Thread(target=run_test, args=(caps3,)),
    Thread(target=run_test, args=(caps4,)),
    Thread(target=run_test, args=(caps5,))
]

for t in threads:
    t.start()

for t in threads:
    t.join()