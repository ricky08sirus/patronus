from app.services.pdf_parser import parse_full_pdf, parse_pdf, extract_tables
PDF_PATH = "/home/ricky/Documents/Amandeep_Yadav_Resume.pdf"

def test_pdf_parser():
    result = parse_pdf("/home/ricky/Documents/Amandeep_Yadav_Resume.pdf")
    assert isinstance(result, list)
    assert len(result) > 0
    assert "page_num" in result[0]
    assert "text" in result[0]
    assert "type" in result[0]
    assert result[0]["page_num"] == 1
    assert result[0]["type"] == "text"
    print(f"✅ Parsed {len(result)} pages successfully")
    print(f"✅ First page preview: {result[0]['text'][:100]}")




def test_extract_tables():
    result = extract_tables(PDF_PATH)

    assert isinstance(result, list)

    if len(result) == 0:
        print("⚠️  No tables found in this PDF — try with Cyber Ireland PDF")
        return

    assert "table_id" in result[0]
    assert "page_num" in result[0]
    assert "headers" in result[0]
    assert "rows" in result[0]
    assert result[0]["type"] == "table"

    print(f"✅ Extracted {len(result)} tables")
    print(f"✅ First table headers: {result[0]['headers']}")



def test_parse_full_pdf(): 
    result = parse_full_pdf(PDF_PATH)
    assert "pages" in result
    assert "tables" in result
    assert "page_count" in result
    assert "table_count" in result
    assert result["page_count"] > 0

    print(f"✅ Full parse done")
    print(f"✅ Pages: {result['page_count']}")
    print(f"✅ Tables: {result['table_count']}")




