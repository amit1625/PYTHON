import pandas as pd
from tabula import read_pdf

# Path to the uploaded PDF
pdf_path = "C:\\Users\\amitv\\Downloads\\[13]3.pdf"

# Extract tables from the PDF
# `pages="all"` extracts tables from all pages; you can specify specific pages if needed.
tables = read_pdf(pdf_path, pages="all", multiple_tables=True, lattice=True)

# Check extracted tables
for i, table in enumerate(tables):
    print(f"Table {i+1}:")
    print(table)
    print("\n")

# Save extracted tables to CSV for further use (optional)
for i, table in enumerate(tables):
    output_csv = f"table_{i+1}.csv"
    table.to_csv(output_csv, index=False)
    print(f"Saved table {i+1} to {output_csv}")
