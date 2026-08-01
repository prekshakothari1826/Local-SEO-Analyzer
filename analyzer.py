from google_business import get_google_business_data
from website_analyzer import analyze_website
from seo_checker import check_local_seo
from score_calculator import calculate_scores
from report_generator import generate_excel_report


def analyze_business(business_name, category, location, website):

    # Get Google Business Data
    business_data = get_google_business_data(
        business_name,
        category,
        location
    )

    # If website wasn't entered,
    # use the one found from Google Business
    if not website:
        website = business_data.get("Website", "")

    # Website Analysis
    website_data = analyze_website(website)

    # Local SEO Analysis
    local_seo_data = check_local_seo(
        website,
        location
    )

    # Score Calculation
    scores = calculate_scores(
        business_data,
        website_data,
        local_seo_data
    )

    # Generate Excel Report
    generate_excel_report(
        business_data,
        website_data,
        local_seo_data,
        scores
    )

    return {
        "business": business_data,
        "website": website_data,
        "seo": local_seo_data,
        "scores": scores
    }