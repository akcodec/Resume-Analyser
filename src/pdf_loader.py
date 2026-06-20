import fitz



def extract_text_from_pdf(pdf_path):

    pages=[]

    try:
        doc=fitz.open(pdf_path)

        for page_num in range(len(doc)):
            page=doc.load_page(page_num)
            text=page.get_text()

            pages.append(
                {
                    "page_number":page_num+1,
                    "text":text,
                }
            )
        doc.close()
        return pages
    except Exception as e:
        raise Exception(
            "The selected file is invalid or corrupted please upload a valid pdf"
        ) from e 

