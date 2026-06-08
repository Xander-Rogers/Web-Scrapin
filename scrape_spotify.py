from bs4 import BeautifulSoup

with open("ue_source.html", "r") as file:
    soup = BeautifulSoup(file, features="html.parser")

    et = soup.findAll("h4")
    i = soup.find("Episode")
    for i in et:
        print(i)


    #etag = et.find_parent("href")

    #print(etag)