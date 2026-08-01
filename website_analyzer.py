import requests
from bs4 import BeautifulSoup


def analyze_website(url):

    data = {
        "SSL (HTTPS)": "No",
        "Mobile Friendly": "Unknown",
        "Meta Title": "Not Found",
        "Meta Description": "Not Found",
        "H1 Tag": "Not Found",
        "Sitemap.xml": "No",
        "Robots.txt": "No",
        "Favicon": "No",
        "Contact Information": "No",
        "Google Maps Embedded": "No",
        "WhatsApp Button": "No"
    }

    if not url:
        return data

    try:

        if not url.startswith("http"):
            url = "https://" + url

        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            return data

        data["SSL (HTTPS)"] = "Yes"

        soup = BeautifulSoup(response.text, "html.parser")

        if soup.title:
            data["Meta Title"] = soup.title.text.strip()

        meta = soup.find("meta", attrs={"name": "description"})
        if meta:
            data["Meta Description"] = meta.get("content", "Not Found")

        h1 = soup.find("h1")
        if h1:
            data["H1 Tag"] = h1.text.strip()

        if soup.find("link", rel=lambda x: x and "icon" in x.lower()):
            data["Favicon"] = "Yes"

        if "contact" in response.text.lower():
            data["Contact Information"] = "Yes"

        if "whatsapp" in response.text.lower():
            data["WhatsApp Button"] = "Yes"

        if "google.com/maps" in response.text.lower():
            data["Google Maps Embedded"] = "Yes"

        sitemap = requests.get(url + "/sitemap.xml")

        if sitemap.status_code == 200:
            data["Sitemap.xml"] = "Yes"

        robots = requests.get(url + "/robots.txt")

        if robots.status_code == 200:
            data["Robots.txt"] = "Yes"

    except:
        pass

    return data