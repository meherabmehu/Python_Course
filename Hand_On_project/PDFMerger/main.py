from PyPDF2 import PdfWriter

# Create a PDF writer object
merger = PdfWriter()

pdfs = []
n = int(input("How many PDFs do you want to merge? "))

# Loop to collect PDF filenames from user
for i in range(n):
    name = input(f"Enter the name of PDF {i + 1} (with .pdf extension): ")
    pdfs.append(name)

# Merge each PDF
for pdf in pdfs:
    merger.append(pdf)

# Write the merged output
merger.write("merged-pdf.pdf")
merger.close()

print("✅ All PDFs merged successfully into 'merged-pdf.pdf'")
