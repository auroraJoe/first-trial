from openpyxl import Workbook, load_workbook


# write to Excel file
wb = Workbook()         # Workbook capital letter!!!!!!!!
ws = wb.active
ws.a1 = "id"
ws.b1 = "name"
ws.c1 = "price"
ws.d1 = "in_stock"
ws.append([1234, "egg", 0.40, True])
ws.append([1304, "wheat flower", 1.50, True])
ws.append([1503, "wheat grain", 0.50, False])
wb.save("product list.xlsx")

# read from Excel file

wb = load_workbook("product list.xlsx")
ws = wb.active
for row in ws.iter_rows(values_only=True):
    print(row)

