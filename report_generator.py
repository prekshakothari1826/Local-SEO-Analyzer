from openpyxl import Workbook
import os


def generate_excel_report(
    business_data,
    website_data,
    seo_data,
    scores
):

    os.makedirs("reports", exist_ok=True)

    wb = Workbook()

    # --------------------------------
    # Sheet 1
    # --------------------------------
    ws1 = wb.active
    ws1.title = "Business Information"

    ws1.append(["Field", "Value"])

    for key, value in business_data.items():
        ws1.append([key, value])

    # --------------------------------
    # Sheet 2
    # --------------------------------
    ws2 = wb.create_sheet("SEO Audit Results")

    ws2.append(["Parameter", "Result"])

    for key, value in website_data.items():
        ws2.append([key, value])

    for key, value in seo_data.items():
        ws2.append([key, value])

    ws2.append([])
    ws2.append(["Scores", ""])

    for key, value in scores.items():
        ws2.append([key, value])

    # --------------------------------
    # Sheet 3
    # --------------------------------
    ws3 = wb.create_sheet("Recommendations")

    ws3.append(["Issue", "Recommendation"])

    for key, value in website_data.items():

        if value in ["No", "Not Found", "Unknown"]:

            ws3.append([
                key,
                f"Improve {key}"
            ])

    for key, value in seo_data.items():

        if value == "No":

            ws3.append([
                key,
                f"Improve {key}"
            ])

    if ws3.max_row == 1:
        ws3.append([
            "No Issues",
            "Website is well optimized."
        ])

    wb.save("reports/SEO_Report.xlsx")

    print("\nExcel Report Generated Successfully!")