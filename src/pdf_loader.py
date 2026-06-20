import fitz


def extract_text_from_pdf(uploaded_file):

    text = ""

    try:

        pdf_bytes = uploaded_file.read()

        doc = fitz.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        for page in doc:
            text += page.get_text()

        return text

    except Exception as e:

        raise Exception(
            "The selected file is invalid or corrupted. Please upload a valid PDF."
        ) from e