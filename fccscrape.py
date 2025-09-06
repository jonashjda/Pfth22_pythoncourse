import requests
from bs4 import BeautifulSoup


def scrape():
    response = requests.get("https://tracking.postnord.com/en/?id=00370730257588366341")
    soup = BeautifulSoup(response.text, 'html.parser')
    headings = soup.select(".consignor ng-star-inserted")
    for heading in headings:
        print(heading)
    print(soup.select(".consignor.ng-star-inserted"))
    print("Done")

if __name__ == "__main__":
    scrape()