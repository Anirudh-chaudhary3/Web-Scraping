import pandas as pd
import time
import warnings
warnings.filterwarnings('ignore')
import requests
from bs4 import BeautifulSoup

print("Year list creating....")
years = list(range(2023, 2026))
print("Done !!!")
print(years, end=" ")
print("\n")
print("Source Link Accessed")
url_start = "https://www.basketball-reference.com/awards/awards_{}.html"

print("Extracting HTML files into MVP Directory")
for year in years:
    print("Started for {}".format(year))
    url = url_start.format(year)
    data = requests.get(url)

    with open("MVP/{}.html".format(year), "w+", encoding = "utf-8") as f:
        time.sleep(5)
        f.write(data.text)
    print("Successfully Done...!!!")
    print("\n")


print("Extracting Table Data from HTML files located into MVP Directory")
all_dfs = []
for year in years:
    print("Extracting Data For {}".format(year))
    with open("MVP/{}.html".format(year), encoding = "utf-8") as f:
        page = f.read()

        soup = BeautifulSoup(page, "html.parser")

        soup.find("tr", class_="over_header").decompose()

        mvp_table = soup.find(id = "mvp")


        mvp = pd.read_html(str(mvp_table))[0]

        mvp["Year"] = year

        all_dfs.append(mvp)
    
    print("Extraction Done for {}".format(year))
    print("\n")

print("all dataframes concatenated")
mvps = pd.concat(all_dfs)

print("save data into csv (Comma Separated Values) format")
mvps.to_excel("mvps.xlsx")

print("Execution Completed....!!!")