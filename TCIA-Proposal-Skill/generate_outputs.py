import json
import csv
import sys
import os
from pypdf import PdfReader, PdfWriter
from fpdf import FPDF
from fpdf.enums import XPos, YPos

def generate_tsv(data, output_path):
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter='\t')
        # Horizontal format: Questions as headers, Answers as a single row
        headers = list(data.keys())
        answers = [str(data[k]) for k in headers]
        writer.writerow(headers)
        writer.writerow(answers)

def generate_custom_pages(data, abstract_only=True):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    # Header
    pdf.set_font('helvetica', 'B', 12)
    pdf.cell(pdf.epw, 10, 'TCIA Data Submission Agreement - Supplemental', border=0, align='C', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(5)

    if abstract_only:
        pdf.set_font('helvetica', 'B', 14)
        pdf.cell(pdf.epw, 10, "EXHIBIT A: DESCRIPTION OF SUBMISSION DATA", border=0, align='L', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(4)
        pdf.set_font('helvetica', '', 11)
        pdf.multi_cell(pdf.epw, 5, data.get("Dataset Abstract", data.get("Abstract", "No abstract provided.")))
        pdf.ln(5)
        pdf.multi_cell(pdf.epw, 5, "See Exhibit C for full proposal.")
    else:
        pdf.set_font('helvetica', 'B', 14)
        pdf.cell(pdf.epw, 10, "EXHIBIT C: FULL PROPOSAL DETAILS", border=0, align='L', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(4)
        for key, value in data.items():
            pdf.set_font('helvetica', 'B', 11)
            pdf.multi_cell(pdf.epw, 5, f"{key}:")
            pdf.set_font('helvetica', '', 11)
            pdf.multi_cell(pdf.epw, 5, f"{value}")
            pdf.ln(2)

    temp_path = "temp_custom.pdf" if abstract_only else "temp_exhibit_c.pdf"
    pdf.output(temp_path)
    return temp_path

def generate_pdf(data, template_path, output_path):
    reader = PdfReader(template_path)
    writer = PdfWriter()
    num_pages = len(reader.pages)

    # Pages 1-5 of template (indices 0-4)
    for i in range(min(5, num_pages)):
        writer.add_page(reader.pages[i])

    # Custom Exhibit A (Replacing index 5 if it exists)
    exhibit_a_path = generate_custom_pages(data, abstract_only=True)
    a_reader = PdfReader(exhibit_a_path)
    for page in a_reader.pages:
        writer.add_page(page)

    # Original Exhibit B (index 6 if it exists)
    if num_pages >= 7:
        writer.add_page(reader.pages[6])

    # Custom Exhibit C (Appended)
    exhibit_c_path = generate_custom_pages(data, abstract_only=False)
    c_reader = PdfReader(exhibit_c_path)
    for page in c_reader.pages:
        writer.add_page(page)

    # Any remaining pages from the template (indices 7 onwards)
    if num_pages > 7:
        for i in range(7, num_pages):
            writer.add_page(reader.pages[i])

    with open(output_path, "wb") as f:
        writer.write(f)

    # Cleanup
    os.remove(exhibit_a_path)
    os.remove(exhibit_c_path)

def main():
    if len(sys.argv) < 2:
        print("Usage: python generate_outputs.py <data_json_path>")
        sys.exit(1)

    with open(sys.argv[1], 'r') as f:
        data = json.load(f)

    generate_tsv(data, 'proposal.tsv')

    template_path = os.path.join(os.path.dirname(__file__), 'resources', 'dsa_template.pdf')
    if os.path.exists(template_path):
        generate_pdf(data, template_path, 'proposal_dsa.pdf')
        print("Generated proposal.tsv and proposal_dsa.pdf")
    else:
        print("Generated proposal.tsv (DSA template not found, skipping PDF)")

if __name__ == "__main__":
    main()
