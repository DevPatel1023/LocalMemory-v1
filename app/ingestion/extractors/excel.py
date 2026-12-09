from openpyxl import load_workbook

def excel(path: str) -> dict: 
    try:
        workbook = load_workbook(
                    path,
                    data_only=True,
                    read_only=True
                )
        
        sheets_content = []
        
        try:
            for sheet in workbook.worksheets:
                rows = []
        
                for row in sheet.iter_rows(values_only=True):
                    rows.append(" | ".join(str(value) if value is not None else "" for value in row))
        
                sheets_content.append(
                        f"Sheet: {sheet.title}\n" +
                        "\n".join(rows)
                        )
        finally:
            workbook.close()
        
        content = "\n\n".join(sheets_content)
        return {
            "success": True,
            "file_name": path.name,
            "file_type": ".xlsx",
            "content": content,
            "error": None
        }
    except Exception as e:
        return {
            "success": False,
            "file_name": path.name,
            "file_type": ".xlsx",
            "content": None,
            "error": str(e)
        }
        