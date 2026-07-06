from openpyxl import load_workbook

wb=load_workbook(filename="demoexcel.xlsx")
sh=wb['Sheet']

row_count=sh.max_row 
column_count=sh.max_column

print(row_count)
print(column_count)

for i in range(1, row_count+1):
    for j in range(1, column_count+1):
        print(sh.cell(row=i, column=j).value)