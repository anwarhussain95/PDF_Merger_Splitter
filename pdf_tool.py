from pypdf import PdfReader, PdfWriter

print("===== PDF TOOL =====")
print("1. Merge PDFs")
print("2. Split PDF")

choice = input("Enter choice: ")

if choice == "1":
    pdf1 = input("Enter first PDF: ")
    pdf2 = input("Enter second PDF: ")

    writer = PdfWriter()

    for pdf in [pdf1, pdf2]:
        reader = PdfReader(pdf)
        for page in reader.pages:
            writer.add_page(page)

    with open("merged.pdf", "wb") as output:
        writer.write(output)

    print("PDFs merged successfully!")

elif choice == "2":
    pdf = input("Enter PDF name: ")

    reader = PdfReader(pdf)

    for i, page in enumerate(reader.pages):
        writer = PdfWriter()
        writer.add_page(page)

        with open(f"page_{i+1}.pdf", "wb") as output:
            writer.write(output)

    print("PDF split successfully!")

else:
    print("Invalid choice!")