
from pypdf import PdfReader


def extract_resume_text(uploaded_file):

    try:
        # Read uploaded PDF
        reader = PdfReader(uploaded_file)

        # Check whether PDF is encrypted
        if reader.is_encrypted:
            return "ERROR: Password-protected PDFs are not supported."

        resume_text = ""

        # Extract text from every page
        for page in reader.pages:
            text = page.extract_text()

            if text:
                resume_text += text + "\n"

        # Check whether text was extracted
        if not resume_text.strip():
            return "ERROR: No readable text found in this PDF."

        return resume_text

    except Exception as e:
        return f"ERROR: Unable to read resume: {e}"
