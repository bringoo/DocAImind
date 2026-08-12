import pymupdf 
from pathlib import Path
from typing import List, Dict, Any


class PDFService:

    @staticmethod
    def extract_content(pdf_path: Path) -> List[Dict[str, Any]]:
        """
        Extracts text, tables, and form field inputs from a PDF document.
        """
        document = pymupdf.open(pdf_path)
        pages = []

        for page_number, page in enumerate(document):
            # 1. Extract Plain Text
            text = page.get_text()

            # 2. Extract Form Fields (Widgets)
            form_fields = []
            for widget in page.widgets():
                form_fields.append({
                    "name": widget.field_name,
                    "value": widget.field_value,
                    "type": widget.field_type_string,  # e.g., 'Text', 'CheckBox', 'RadioButton'
                    "rect": list(widget.rect)           # Coordinates [x0, y0, x1, y1]
                })

            # 3. Extract Tables
            tables = []
            tabs = page.find_tables()  # PyMuPDF built-in table finder
            for tab in tabs:
                tables.append({
                    "data": tab.extract(),             # List of lists (rows and columns)
                    "row_count": tab.row_count,
                    "col_count": tab.col_count,
                    "bbox": list(tab.bbox)             # Table boundary box [x0, y0, x1, y1]
                })

            # Append compiled page content
            pages.append({
                "page": page_number + 1,
                "text": text,
                "form_fields": form_fields,
                "tables": tables
            })

        document.close()
        return pages