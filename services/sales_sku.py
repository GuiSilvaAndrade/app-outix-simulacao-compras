from services.update_data import *


def sales_sku(qty_lines: int, excel_new, sku: str) -> int:  

    qty_sales = 0  

    for i in range(qty_lines):

        if excel_new['Código'][i] == sku:
            qty_sales_aux = excel_new['Saídas'][i]               
            qty_sales = update_data(qty_sales_aux)                 
            break     
    
    return qty_sales 