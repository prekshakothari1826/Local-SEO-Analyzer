def calculate_scores(
    business_data,
    website_data,
    seo_data
):

    business_score = 0
    website_score = 0
    local_score = 0

    # ----------------------------
    # Google Business Profile
    # ----------------------------

    if business_data["Rating"] != "Not Available":
        business_score += 10

    if business_data["Total Reviews"] != "Not Available":
        business_score += 10

    if business_data["Website"] != "Not Available":
        business_score += 10

    if business_data["Phone"] != "Not Available":
        business_score += 10

    if business_data["Address"] != "Not Available":
        business_score += 10

    if business_data["Business Hours"] != "Not Available":
        business_score += 10

    if business_data["Google Maps Link"] != "Not Available":
        business_score += 10

    # ----------------------------
    # Website SEO
    # ----------------------------

    for value in website_data.values():

        if value in ["Yes", True]:
            website_score += 5

        elif value not in ["Not Found", "No", "Unknown"]:
            website_score += 5

    # ----------------------------
    # Local SEO
    # ----------------------------

    for value in seo_data.values():

        if value == "Yes":
            local_score += 5

    overall = business_score + website_score + local_score

    if overall > 100:
        overall = 100

    return {
        "Google Business Profile": business_score,
        "Website SEO": website_score,
        "Local SEO": local_score,
        "Overall Score": overall
    }