from os.path import exists
import pdfplumber
import json
import os
def parse_pdf(file_path: str) -> list: 
    """ parse the pdf page by page and extract the data out of it  """
    pages = []
    with pdfplumber.open(file_path) as pdf: 
        for page in pdf.pages: 
            text = page.extract_text()
            if not text: 
                continue

            pages.append({
                "page_num": page.page_number,
                "text":     text.strip(),
                "type":     "text"
            })

    return pages 

def extract_tables(file_path: str) -> list:
   
    tables = []
    table_id = 0

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:

            # Extract all tables on this page
            page_tables = page.extract_tables()

            # Skip if no tables on this page
            if not page_tables:
                continue

            for raw_table in page_tables:

                # Skip empty tables
                if not raw_table:
                    continue

                # First row is the header
                headers = raw_table[0]

                # Rest are data rows
                rows = raw_table[1:]

                # Clean None values
                headers = [
                    str(h).strip() if h else f"column_{i}"
                    for i, h in enumerate(headers)
                ]

                # Convert each row to a dictionary
                structured_rows = []
                for row in rows:
                    if not any(row):   # skip completely empty rows
                        continue
                    row_dict = {
                        headers[i]: str(cell).strip() if cell else ""
                        for i, cell in enumerate(row)
                    }
                    structured_rows.append(row_dict)

                table_id += 1
                tables.append({
                    "table_id":  f"t_{table_id:03d}",
                    "page_num":  page.page_number,
                    "headers":   headers,
                    "rows":      structured_rows,
                    "row_count": len(structured_rows),
                    "type":      "table"
                })

    return tables




def parse_full_pdf(file_path: str, output_dir: str = None) -> dict:
    """
    Master function — extracts both text and tables.
    Optionally saves to JSON files.

    Input:  file path, optional output directory
    Output: dict with pages and tables
    """
    print(f"► Parsing text from {file_path}...")
    pages = parse_pdf(file_path)
    print(f"✓ Extracted {len(pages)} pages")

    print(f"► Extracting tables from {file_path}...")
    tables = extract_tables(file_path)
    print(f"✓ Extracted {len(tables)} tables")

    result = {
        "file_path":   file_path,
        "page_count":  len(pages),
        "table_count": len(tables),
        "pages":       pages,
        "tables":      tables
    }

    # Save to JSON files if output_dir is given
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

        # Save pages
        pages_path = os.path.join(output_dir, "pages.json")
        with open(pages_path, "w") as f:
            json.dump(pages, f, indent=2)
        print(f"✓ Pages saved to {pages_path}")

        # Save tables
        tables_path = os.path.join(output_dir, "tables.json")
        with open(tables_path, "w") as f:
            json.dump(tables, f, indent=2)
        print(f"✓ Tables saved to {tables_path}")

    return result




