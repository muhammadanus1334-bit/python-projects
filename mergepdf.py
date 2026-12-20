import os 
from PyPDF2 import PdfWriter
merger=PdfWriter()
file=[file for file in os.listdir("docu") if file.endswith(".pdf")]
for files in file:
   merger.append("docu/"+files)
merger.write("merger.pdf")
merger.close()
