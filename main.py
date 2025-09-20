from openpyxl import load_workbook
import pandas as pd

from services.update_data import *
from services.sales_sku import *


# Model
excel_write = load_workbook("data/models/Model.xlsx") # Openpyxl
excel_read = pd.read_excel("data/models/Model.xlsx") # Pandas

# Stock
stock_full = pd.read_csv("data/input/estoque_full.csv", sep=";")  
stock_geral = pd.read_csv("data/input/estoque_geral.csv", sep=";")  

# Sales
sales_week_4 = pd.read_csv("data/input/saidas_semana_4.csv", sep=";")  
sales_week_3 = pd.read_csv("data/input/saidas_semana_3.csv", sep=";")  
sales_week_2 = pd.read_csv("data/input/saidas_semana_2.csv", sep=";")  
sales_week_1 = pd.read_csv("data/input/saidas_semana_1.csv", sep=";")  
sales_penult_month = pd.read_csv("data/input/saidas_penultimo_mes.csv", sep=";")  


# Number of rows in the spreadsheet
qty_lines_brasfort = excel_read.SKU.count()
qty_lines_lotus = excel_read.SKU_LOTUS.count()

qty_lines_stock_full = stock_full.Código.count()
qty_lines_stock_geral = stock_geral.Código.count()

qty_lines_sales_week_4 = sales_week_4.Código.count()
qty_lines_sales_week_3 = sales_week_3.Código.count()
qty_lines_sales_week_2 = sales_week_2.Código.count()
qty_lines_sales_week_1 = sales_week_1.Código.count()
qty_lines_sales_penult_month = sales_penult_month.Código.count()


for business in ["Brasfort", "Lotus"]:

    if business == "Brasfort":        
        qty_lines = qty_lines_brasfort    
        excel_new = excel_write["Brasfort"]
    else:
        qty_lines = qty_lines_lotus
        excel_new = excel_write["Lotus"]


    for row in range(qty_lines):        

        if business == "Brasfort":        
            sku = excel_read['SKU'][row] 

        else:
            sku = excel_read['SKU_LOTUS'][row]  


        # SAÍDAS PENULTIMO MÊS
        sales_p30 = sales_sku(qty_lines_sales_penult_month, sales_penult_month, sku) 
        excel_new[f'I{row + 2}'] = sales_p30

        # SAÍDAS SEMANA 1 
        sales_s1 = sales_sku(qty_lines_sales_week_1, sales_week_1, sku)
        excel_new[f'K{row + 2}'] = sales_s1

        # SAÍDAS SEMANA 2       
        sales_s2 = sales_sku(qty_lines_sales_week_2, sales_week_2, sku)
        excel_new[f'L{row + 2}'] = sales_s2

        # SAÍDAS SEMANA 3 
        sales_s3 = sales_sku(qty_lines_sales_week_3, sales_week_3, sku) 
        excel_new[f'M{row + 2}'] = sales_s3

        # SAÍDAS SEMANA 4   
        sales_s4 = sales_sku(qty_lines_sales_week_4, sales_week_4, sku)
        excel_new[f'N{row + 2}'] =  sales_s4    


        # Stock Geral
        for i in range(qty_lines_stock_geral):
            if stock_geral['Código'][i] == sku:
                qty_stock_geral = stock_geral['Quantidade'][i]                  
                qty_stock_geral = update_data(qty_stock_geral)
                excel_new[f'O{row + 2}'] = qty_stock_geral              
                break  


        # Stock Full
        for i in range(qty_lines_stock_full):
            if stock_full['Código'][i] == sku:
                qty_stock_full = stock_full['Quantidade'][i]  
                qty_stock_full = update_data(qty_stock_full)
                excel_new[f'P{row + 2}'] = qty_stock_full              
                break  


        # Check minimum sku purchase
        if business == "Brasfort":
            min = int(excel_read['MÍNIMO'][row])

        else:
            min = int(excel_read['MÍNIMO_LOTUS'][row])


        sales_period = sales_p30 + sales_s1 + sales_s2 + sales_s3 + sales_s4
        stock_total = qty_stock_full + qty_stock_geral

        # purchase suggestion
        suggestion = sales_period - qty_stock_geral

        if sales_period != 0 or stock_total != 0:

            if sales_period >= qty_stock_geral:

                # Calculates purchase quantity according to the minimum
                for i in range(1, 10000):
                    if min * i >= suggestion:
                        qty = min * i
                        excel_new[f"G{row + 2}"] = qty
                        break


    excel_write.save("data/output/Simulação de Compra.xlsx")




