from resume_parser import extract_resume_text

with open("sample_resume.pdf", "rb") as file:
    result = extract_resume_text(file)

print(result)
