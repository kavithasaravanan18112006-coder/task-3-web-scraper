import requests
from bs4 import BeautifulSoup

# News website URL (Example: BBC News)
url = "https://www.bbc.com/news"

try:
    # Send GET request
    response = requests.get(url)

    # Check status
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, "html.parser")

        # Find headlines (BBC uses h2 tags for headlines)
        headlines = soup.find_all("h2")

        # Open file to save headlines
        with open("headlines.txt", "w", encoding="utf-8") as file:
            for headline in headlines:
                text = headline.get_text().strip()
                if text:
                    file.write(text + "\n")

        print("Headlines saved successfully!")

    else:
        print("Failed to retrieve website")

except Exception as e:
    print("Error:", e)
