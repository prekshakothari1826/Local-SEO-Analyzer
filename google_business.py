from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from webdriver_manager.chrome import ChromeDriverManager

from urllib.parse import quote
import re
import time


def get_google_business_data(business_name, category, location):

    search_query = f"{business_name} {location}"

    business = {
        "Business Name": business_name,
        "Category": category,
        "Location": location,
        "Rating": "Not Available",
        "Total Reviews": "Not Available",
        "Website": "Not Available",
        "Phone": "Not Available",
        "Address": "Not Available",
        "Business Hours": "Not Available",
        "Google Maps Link": "Not Available"
    }

    driver = webdriver.Chrome(
        service=Service(
            ChromeDriverManager().install()
        )
    )

    driver.maximize_window()

    wait = WebDriverWait(driver, 20)

    try:

        # -----------------------------
        # Open Google Maps Search
        # -----------------------------
        maps_url = (
            "https://www.google.com/maps/search/"
            + quote(search_query)
        )

        print("Opening Google Maps...")
        print("Searching:", search_query)

        driver.get(maps_url)

        # -----------------------------
        # Wait for Results
        # -----------------------------
        results_panel = wait.until(
            EC.presence_of_element_located(
                (
                    By.CSS_SELECTOR,
                    'div[role="feed"]'
                )
            )
        )

        time.sleep(3)

        print("Results Loaded")

        # -----------------------------
        # Collect Business Links
        # -----------------------------
        business_links = []

        seen = set()

        while len(business_links) < 5:

            cards = driver.find_elements(
                By.CSS_SELECTOR,
                'a[href*="/maps/place/"]'
            )

            for card in cards:

                try:

                    name = card.get_attribute(
                        "aria-label"
                    )

                    link = card.get_attribute(
                        "href"
                    )

                    if (
                        name
                        and link
                        and link not in seen
                    ):

                        seen.add(link)

                        business_links.append(
                            (name, link)
                        )

                except:
                    pass

            if business_links:
                break

            driver.execute_script(
                """
                arguments[0].scrollTop =
                arguments[0].scrollHeight;
                """,
                results_panel
            )

            time.sleep(2)

                # -----------------------------
        # No Business Found
        # -----------------------------
        if not business_links:

            driver.quit()

            return business


        # -----------------------------
        # Open First Business
        # -----------------------------
        first_name, first_link = business_links[0]

        print("Opening:", first_name)

        driver.get(first_link)

        time.sleep(5)

        business["Google Maps Link"] = first_link


        # -----------------------------
        # Business Name
        # -----------------------------
        try:

            headings = driver.find_elements(
                By.TAG_NAME,
                "h1"
            )

            for heading in headings:

                if heading.text.strip():

                    business["Business Name"] = (
                        heading.text.strip()
                    )

                    break

        except:
            pass


        # -----------------------------
        # Rating
        # -----------------------------
        try:

            rating = driver.find_element(
                By.CSS_SELECTOR,
                'div.F7nice span[aria-hidden="true"]'
            )

            business["Rating"] = rating.text

        except:
            pass


        # -----------------------------
        # Total Reviews
        # -----------------------------
        try:

            review_button = driver.find_element(
                By.CSS_SELECTOR,
            'button[jsaction*="pane.reviewChart.moreReviews"]'
            )

            review_text = review_button.text

            match = re.search(r'([\d,]+)', review_text)

            if match:
                business["Total Reviews"] = match.group(1)

        except:
            pass
        # -----------------------------
        # Address
        # -----------------------------
        try:
            address = driver.find_element(
                By.CSS_SELECTOR,
                'button[data-item-id="address"]'
            )

            text = address.get_attribute("aria-label")

            if not text:
                text = address.text

            business["Address"] = re.sub(
                r"^Address:\s*",
                "",
                text
            ).strip()

        except:
            pass


        # -----------------------------
        # Phone
        # -----------------------------
        try:
            phone = driver.find_element(
                By.CSS_SELECTOR,
                'button[data-item-id^="phone"]'
            )

            text = phone.get_attribute("aria-label")

            if not text:
                text = phone.text

            business["Phone"] = re.sub(
                r"^Phone:\s*",
                "",
                text
            ).strip()

        except:
            pass


        # -----------------------------
        # Website
        # -----------------------------
        try:
            website = driver.find_element(
                By.CSS_SELECTOR,
                'a[data-item-id="authority"]'
            )

            href = website.get_attribute("href")

            if href:
                business["Website"] = href

        except:
            pass


        # -----------------------------
        # Business Hours
        # -----------------------------
        try:

            hours = driver.find_element(
                By.CSS_SELECTOR,
                'div[aria-label*="Hours"]'
            )

            business["Business Hours"] = hours.text

        except:

            try:

                hours = driver.find_element(
                    By.CSS_SELECTOR,
                    'button[data-item-id="oh"]'
                )

                business["Business Hours"] = hours.text

            except:
                pass



    except Exception as e:
        print("Error:", e)

    finally:
        driver.quit()

    return business