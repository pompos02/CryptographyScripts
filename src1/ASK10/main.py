
## DID NOT MANAGE TO SOLVE

from pdfminer.high_level import extract_text

# Path to the PDF file
pdf_path = 'course-1-introduction.pdf'

# Extract text from the PDF file
text = extract_text(pdf_path)

# Path to the output text file
output_file = 'output.txt'

# Write the extracted text to the output file
with open(output_file, 'w') as f:
    f.write(text)

print(f"Text extracted from {pdf_path} has been saved to {output_file}")
