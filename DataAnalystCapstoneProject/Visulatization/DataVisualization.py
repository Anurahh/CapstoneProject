

from PyPDF2 import PdfMerger

pdfs = [
    r"C:/Users/User/Documents/gateme/12622002023 (5).pdf",
    r"C:/Users/User/Documents/gateme/Roll No.  12622002023 (2).pdf",
    r"C:/Users/User/Documents/gateme/Roll No.  12622002023.pdf",
    r"C:/Users/User/Documents/gateme/WhatsApp Image 2023-04-17 at 08.53.08 (1).jpg",
    r"C:/Users/User/Documents/gateme/WhatsApp Image 2023-04-17 at 09.00.35.jpg"
]

merger = PdfMerger()

for pdf in pdfs:
    merger.append(pdf)

merger.write(r"C:/Users/User/Documents/gateme/merged.pdf")
merger.close()
