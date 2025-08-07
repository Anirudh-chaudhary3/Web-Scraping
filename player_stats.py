import pandas as pd
import time
import warnings
warnings.filterwarnings('ignore')
import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

service = Service(r"C:\Users\vrani\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service)

player_stats_url = "https://www.basketball-reference.com/leagues/NBA_{}_per_game.html"

print("Year list created")
years = list(range(1991, 2022))

for year in years:
    print("Extracting HTML Content into PLAYER Directory for {}".format(year))
    url = player_stats_url.format(year)
    driver.get(url)
    driver.execute_script("window.scrollTo(1,1000)")
    time.sleep(2)
    html = driver.page_source
    with open("PLAYER/{}.html".format(year), "w+", encoding="utf-8") as f:
        f.write(html)
    print("Extraction Done for {}".format(year))

for year in years:
    print("Extracting Date From HTML Content for {}".format(year))
    player_df = []
    with open("PLAYER/{}.html".format(year), encoding="utf-8") as f:
        page = f.read()

    # create a parser class to extract table from the page
        soup = BeautifulSoup(page, "html.parser")

    # remove the top row of the table
        soup.find("tr", class_="thead").decompose()

    # remove all other page elements and only find the specific table we want
        player_table = soup.find(id="per_game_stats")

    # convert the table into a string
    # you'll get a list of dataframes so just get the first index.
        player = pd.read_html(str(player_table))[0]
        player["Year"] = year
        player_df.append(player)
    
    print("Data Extraction Successful for {}".format(year))

players = pd.concat(player_df)
players.to_csv("players.csv")
print("Saved Data Successfully")