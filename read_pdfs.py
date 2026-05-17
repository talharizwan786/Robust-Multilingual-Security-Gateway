import PyPDF2
import sys

def read_pdf_to_file(pdf_path, txt_path):
    print(f'Reading {pdf_path} into {txt_path}')
    try:
        with open(pdf_path, 'rb') as f, open(txt_path, 'w', encoding='utf-8') as out_f:
            reader = PyPDF2.PdfReader(f)
            for i, page in enumerate(reader.pages):
                text = page.extract_text()
                if text:
                    out_f.write(f'--- Page {i+1} ---\n')
                    out_f.write(text + '\n')
    except Exception as e:
        print(f'Error reading {pdf_path}: {e}')

read_pdf_to_file('d:/University/4th Semester/AI/Lab/MidLab/FA24-BCS-050(MidLab Report).pdf', 'd:/University/4th Semester/AI/Lab/Final Lab/midlab_report.txt')
