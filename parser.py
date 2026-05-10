import tempfile
from pdfminer.high_level import extract_text

def get_resume_text(uploaded_file):

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:

        uploaded_file.save(temp_file.name)

        text = extract_text(temp_file.name)

        return text