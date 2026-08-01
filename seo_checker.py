import requests


def check_local_seo(url, location):

    seo = {
        "Location in Meta Title": "No",
        "Location in Meta Description": "No",
        "Location in H1": "No",
        "Location in Page Content": "No",
        "Google Maps Embedded": "No",
        "NAP Available": "No",
        "Contact Page": "No"
    }

    if not url:
        return seo

    try:

        if not url.startswith("http"):
            url = "https://" + url

        response = requests.get(url, timeout=10)

        html = response.text.lower()

        if location.lower() in html:
            seo["Location in Page Content"] = "Yes"

        if "google.com/maps" in html:
            seo["Google Maps Embedded"] = "Yes"

        if "contact" in html:
            seo["Contact Page"] = "Yes"

        if "phone" in html or "address" in html:
            seo["NAP Available"] = "Yes"

    except:
        pass

    return seo