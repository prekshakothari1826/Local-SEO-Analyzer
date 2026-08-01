import customtkinter as ctk
from tkinter import messagebox

# Backend
from analyzer import analyze_business


# -----------------------------
# Appearance
# -----------------------------
ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("green")


# -----------------------------
# Main Window
# -----------------------------
app = ctk.CTk()

app.title("Local SEO Analyzer")
app.geometry("760x760")
app.resizable(False, False)

# Background Color
app.configure(fg_color="#ECFDF5")


# -----------------------------
# Analyze Button Function
# -----------------------------
def start_analysis():

    business_name = business_name_entry.get().strip()
    category = category_entry.get().strip()
    location = location_entry.get().strip()
    website = website_entry.get().strip()

    if not business_name:
        messagebox.showerror(
            "Error",
            "Please enter Business Name."
        )
        return

    if not category:
        messagebox.showerror(
            "Error",
            "Please enter Business Category."
        )
        return

    if not location:
        messagebox.showerror(
            "Error",
            "Please enter Location."
        )
        return

    status_box.configure(state="normal")
    status_box.delete("1.0", "end")

    def log(msg):
        status_box.insert("end", msg + "\n")
        status_box.see("end")
        app.update()

    try:

        log("🔍 Starting Local SEO Analysis...\n")

        log("🌐 Fetching Google Business Profile...")

        data = analyze_business(
            business_name,
            category,
            location,
            website
        )

        log("✅ Google Business Profile Retrieved")

        log("")

        log("💻 Website Analysis Completed")

        log("📈 Local SEO Analysis Completed")

        log("📊 SEO Score Calculated")

        log("📁 Excel Report Generated")

        log(f"📊 Overall SEO Score: {data['scores']['Overall Score']}/100")

        log("")

        log("🎉 Analysis Completed Successfully!")

        overall_score = data["scores"]["Overall Score"]

        messagebox.showinfo(
            "Analysis Complete",
            f"""🎉 Local SEO Analysis Completed!

        Business : {business_name}
        Category : {category}
        Location : {location}

        Overall SEO Score : {overall_score}/100

        📄 Report saved as:
        reports/SEO_Report.xlsx"""
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )

    finally:

        status_box.configure(state="disabled")


# -----------------------------
# Title
# -----------------------------
title = ctk.CTkLabel(
    app,
    text="Local SEO Analyzer",
    font=("Helvetica", 30, "bold"),
    text_color="#065F46"
)

title.pack(pady=(25,5))


# -----------------------------
# Subtitle
# -----------------------------
subtitle = ctk.CTkLabel(
    app,
    text="Analyze your Local SEO performance with one click",
    font=("Helvetica",14),
    text_color="#4B5563"
)

subtitle.pack()

# -----------------------------
# Main Card
# -----------------------------
card = ctk.CTkFrame(
    app,
    width=600,
    height=600,
    corner_radius=20,
    fg_color="#FFFFFF",
    border_width=2,
    border_color="#A7F3D0"
)

card.pack(pady=25)
card.pack_propagate(False)


# -----------------------------
# Business Name
# -----------------------------
business_name_label = ctk.CTkLabel(
    card,
    text="Business Name",
    font=("Segoe UI",14,"bold"),
    text_color="#374151"
)

business_name_label.pack(anchor="w", padx=60, pady=(25,5))

business_name_entry = ctk.CTkEntry(
    card,
    width=460,
    height=42,
    placeholder_text="e.g. ABC Dental Clinic",
    corner_radius=10
)

business_name_entry.pack()


# -----------------------------
# Business Category
# -----------------------------
category_label = ctk.CTkLabel(
    card,
    text="Business Category",
    font=("Segoe UI",14,"bold"),
    text_color="#374151"
)

category_label.pack(anchor="w", padx=60, pady=(15,5))

category_entry = ctk.CTkEntry(
    card,
    width=460,
    height=42,
    placeholder_text="e.g. Dentist, Restaurant, Skin Clinic",
    corner_radius=10
)

category_entry.pack()


# -----------------------------
# Location
# -----------------------------
location_label = ctk.CTkLabel(
    card,
    text="Location",
    font=("Segoe UI",14,"bold"),
    text_color="#374151"
)

location_label.pack(anchor="w", padx=60, pady=(15,5))

location_entry = ctk.CTkEntry(
    card,
    width=460,
    height=42,
    placeholder_text="e.g. Baner, Pune",
    corner_radius=10
)

location_entry.pack()


# -----------------------------
# Website
# -----------------------------
website_label = ctk.CTkLabel(
    card,
    text="Website URL (Optional)",
    font=("Segoe UI",14,"bold"),
    text_color="#374151"
)

website_label.pack(anchor="w", padx=60, pady=(15,5))

website_entry = ctk.CTkEntry(
    card,
    width=460,
    height=42,
    placeholder_text="https://example.com",
    corner_radius=10
)

website_entry.pack()


# -----------------------------
# Analyze Button
# -----------------------------
analyze_button = ctk.CTkButton(
    card,
    text="🔍 Analyze SEO",
    width=320,
    height=45,
    corner_radius=12,
    fg_color="#10B981",
    hover_color="#059669",
    font=("Segoe UI",15,"bold"),
    command=start_analysis
)

analyze_button.pack(pady=25)


# -----------------------------
# Status Label
# -----------------------------
status_label = ctk.CTkLabel(
    card,
    text="Analysis Status",
    font=("Segoe UI",14,"bold"),
    text_color="#374151"
)

status_label.pack(anchor="w", padx=60)


# -----------------------------
# Status Box
# -----------------------------
status_box = ctk.CTkTextbox(
    card,
    width=460,
    height=140,
    corner_radius=10
)

status_box.pack(pady=(5,0))

status_box.insert(
    "1.0",
    "Ready to analyze...\n"
)

status_box.configure(state="disabled")

# -----------------------------
# Run Application
# -----------------------------
app.mainloop()