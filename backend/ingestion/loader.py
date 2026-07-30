from pathlib import Path
import fitz


def load_pdf(file_path: str) -> list[dict]:
    """
    Load a PDF document.

    Returns:
        [
            {
                "page_number": 1,
                "text": "...",
                "source": "sample.pdf"
            },
            ...
        ]
    """

    document = fitz.open(file_path)

    pages = []

    for page_index, page in enumerate(document):

        text = page.get_text("text").strip()

        if text:

            pages.append(
                {
                    "page_number": page_index + 1,
                    "text": text,
                    "source": Path(file_path).name,
                }
            )

    document.close()

    return pages

def load_txt(file_path: str) -> list[dict]:
    """
    Load a plain text document.
    """

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    return [
        {
            "page_number": 1,
            "text": text,
            "source": Path(file_path).name,
        }
    ]

def load_document(file_path: str) -> list[dict]:
    """
    Detect document type and load it.
    """

    suffix = Path(file_path).suffix.lower()

    if suffix == ".pdf":
        return load_pdf(file_path)

    if suffix == ".txt":
        return load_txt(file_path)

    raise ValueError(f"Unsupported file type: {suffix}")