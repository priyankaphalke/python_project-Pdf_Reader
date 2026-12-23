import pypdf

if __name__ == "__main__":
    read_pdf = pypdf.PdfReader(r"C:\Users\phalk\OneDrive\Desktop\Python Projects\read_pdf\resume.pdf")
    


    print(len(read_pdf.pages))

    page = read_pdf.pages[0]

    print(page.extract_text())
