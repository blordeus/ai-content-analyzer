import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from datetime import datetime

# --- Load cleaned data ---
df = pd.read_csv("../books_analyzed.csv", encoding="utf-8")

# --- Build summary DataFrames ---
rating_counts = df["rating"].value_counts().reset_index()
rating_counts.columns = ["Rating", "Count"]

avg_by_rating = df.groupby("rating")["price"].mean().round(2).reset_index()
avg_by_rating.columns = ["Rating", "Average Price (£)"]

top5 = df.sort_values("price", ascending=False).head(5)[["title", "price", "rating"]]
top5.columns = ["Title", "Price (£)", "Rating"]

five_star = df[df["rating"] == "Five"][["title", "price"]].reset_index(drop=True)
five_star.columns = ["Title", "Price (£)"]

summary_data = {
    "Metric": [
        "Total Books",
        "Average Price",
        "Highest Price",
        "Lowest Price",
        "Most Common Rating"
    ],
    "Value": [
        len(df),
        f"£{df['price'].mean():.2f}",
        f"£{df['price'].max():.2f}",
        f"£{df['price'].min():.2f}",
        rating_counts.iloc[0]["Rating"]
    ]
}
summary_df = pd.DataFrame(summary_data)

# --- Write to Excel with multiple tabs ---
filename = f"books_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"

with pd.ExcelWriter(filename, engine="openpyxl") as writer:
    summary_df.to_excel(writer, sheet_name="Summary", index=False)
    rating_counts.to_excel(writer, sheet_name="Ratings Breakdown", index=False)
    avg_by_rating.to_excel(writer, sheet_name="Avg Price by Rating", index=False)
    top5.to_excel(writer, sheet_name="Top 5 Most Expensive", index=False)
    five_star.to_excel(writer, sheet_name="Five Star Books", index=False)
    df.to_excel(writer, sheet_name="All Books", index=False)

# --- Style the workbook ---
wb = load_workbook(filename)

header_font = Font(bold=True, color="FFFFFF", size=11)
header_fill = PatternFill("solid", fgColor="365349")  # Pine green from your brand
border = Border(
    bottom=Side(style="thin", color="CCCCCC")
)

def style_sheet(ws):
    # Style header row
    for cell in ws[1]:
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="left", vertical="center")

    # Style data rows with alternating color
    for i, row in enumerate(ws.iter_rows(min_row=2), start=2):
        fill_color = "F4F0E8" if i % 2 == 0 else "FFFFFF"  # Cream from your brand
        for cell in row:
            cell.fill = PatternFill("solid", fgColor=fill_color)
            cell.alignment = Alignment(horizontal="left", vertical="center")
            cell.border = border

    # Auto-fit column widths
    for col in ws.columns:
        max_length = max((len(str(cell.value)) for cell in col if cell.value), default=10)
        ws.column_dimensions[get_column_letter(col[0].column)].width = max_length + 4

for sheet_name in wb.sheetnames:
    style_sheet(wb[sheet_name])

wb.save(filename)
print(f"Report saved: {filename}")