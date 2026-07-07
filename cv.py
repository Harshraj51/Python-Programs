from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from io import BytesIO

# Load original PDF
input_path = "/mnt/data/Harshraj_Jaiswal[1].pdf"
reader = PdfReader(input_path)
writer = PdfWriter()

# Create overlay with updated information
packet = BytesIO()
can = canvas.Canvas(packet, pagesize=letter)

# Update positions and content
can.setFont("Helvetica-Bold", 10)
can.drawString(1 * inch, 10.55 * inch, "LinkedIn: www.linkedin.com/in/harshraj-jaiswal-7b5078318")
can.drawString(1 * inch, 10.35 * inch, "10th: Devi Rukmani Hr. Sec. School, Khargone, M.P. (CBSE Board)")
can.drawString(1 * inch, 10.20 * inch, "12th: Priyadarshini Hr. Sec. School, Khargone, M.P. (MP Board)")

# Modify profile section (top of first page)
can.setFont("Helvetica", 9)
can.drawString(1 * inch, 9.75 * inch, "Strong foundation in Data Structures and Algorithms (DSA).")

# Add DSA to Skills
can.drawString(1 * inch, 3.75 * inch, "Data Structures and Algorithms (DSA),")

can.save()

# Move to the beginning of the StringIO buffer
packet.seek(0)

# Create a new PDF with ReportLab content
overlay_pdf = PdfReader(packet)
overlay_page = overlay_pdf.pages[0]

# Merge the overlay with the original first page
first_page = reader.pages[0]
first_page.merge_page(overlay_page)
writer.add_page(first_page)

# Add remaining pages if any
for page in reader.pages[1:]:
    writer.add_page(page)

# Save updated PDF
output_path = "/mnt/data/Harshraj_Jaiswal_Updated.pdf"
with open(output_path, "wb") as f:
    writer.write(f)

output_path
