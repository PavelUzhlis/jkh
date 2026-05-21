
from openpyxl import Workbook

def export_excel(path, data):
    wb = Workbook()
    ws = wb.active

    for row in data:
        ws.append(row)

    wb.save(path)
