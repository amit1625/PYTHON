from fpdf import FPDF

# Initialize the PDF
pdf = FPDF()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()

# Title
pdf.set_font("Arial", size=16, style='B')
pdf.cell(200, 10, txt="Dataset Details from PROMISE Repository", ln=True, align='C')
pdf.ln(10)  # Add a line break

# Add table header
pdf.set_font("Arial", size=12, style='B')
headers = ["Dataset Name", "Number of Metrics", "Number of Instances", "Number of Faults", "Imbalance Ratio (IR)"]
col_widths = [40, 40, 50, 40, 40]

for header, width in zip(headers, col_widths):
    pdf.cell(width, 10, header, border=1, align='C')
pdf.ln()

# Table data
pdf.set_font("Arial", size=12)
data = [
    ["cm1", "21", "496", "48", "10.7"],
    ["kc1", "21", "2096", "325", "18.4"],
    ["kc2", "21", "487", "101", "26.2"],
    ["kc3", "39", "458", "43", "10.4"],
    ["mw1", "37", "403", "31", "8.3"],
    ["pc1", "21", "1107", "76", "7.4"],
    ["pc2", "21", "5460", "23", "0.4"],
    ["pc3", "37", "1125", "140", "14.2"],
    ["pc4", "37", "1399", "178", "14.6"],
    ["camel 1.4", "21", "872", "145", "19.9"],
    ["camel 1.6", "21", "965", "188", "24.2"]
]

# Add data to table
for row in data:
    for item, width in zip(row, col_widths):
        pdf.cell(width, 10, item, border=1, align='C')
    pdf.ln()

# Save PDF
output_path = "Extracted_Dataset_Details.pdf"
pdf.output(output_path)
print(f"PDF saved to {output_path}")