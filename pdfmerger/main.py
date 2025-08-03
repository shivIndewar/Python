from PyPDF2 import PdfWriter

merger = PdfWriter()

pdfs=[]

print("Enter how many PDFs you want to merge:")
num_pdfs = int(input())
for i in range(num_pdfs):
    pdf_name = input(f"Enter the name of PDF {i + 1} (with .pdf extension): ")
    pdfs.append(pdf_name)

# Assuming the PDFs are named as pdf1.pdf, pdf2.pdf, ..., pdf5.pdf
print("Merging the following PDFs:")
for pdf in pdfs:
    merger.append(pdf)

merger.write("merged-pdf.pdf")
merger.close()