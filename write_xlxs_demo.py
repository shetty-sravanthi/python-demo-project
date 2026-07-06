
from openpyxl import Workbook
wb = Workbook()
ws = wb.active

data = [['name', 'country'], ['shrav','usa'], ['sailesh','germany'],['rai', 'australia'], ['puranjay','switzerland']]

for i in data:
    ws.append(i)

wb.save("demoexcel.xlsx")

