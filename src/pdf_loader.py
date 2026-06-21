import fitz
from src.logger import logger
from src.exceptions import InvalidPDFError

logger.info("PDF text extraction started")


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

        raise InvalidPDFError(
            "The selected PDF is invalid or corrupted."
        )

logger.info("PDF text extraction completed")