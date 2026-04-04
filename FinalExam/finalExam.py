import datetime
student_id = "wilhug8130"
today = datetime.datetime.now().strftime("%B %d, %Y")

import csv
import matplotlib.pyplot as plt
from openpyxl import Workbook
from openpyxl.chart import PieChart, Reference

# file path
file_path = "final.csv"


def askUser():
    '''
    This function asks the user for five numbers and calculates the total.
    '''

    total = 0

    # Loop runs 5 times to collect numbers and accumulate total
    for i in range(5):
        num = float(input(f"Enter number {i+1}: "))
        total += num

    print(f"Total of entered numbers: {total}")


def askIncome():
    '''
    This function collects 5 names and incomes and appends them to final.csv.
    '''

    # Loop runs 5 times to collect name and income, then writes to file
    with open(file_path, "a", newline = "") as file:
        writer = csv.writer(file)

        for i in range(5):
            name = input(f"Enter name {i+1}: ")
            income = input(f"Enter annual income for {name}: ")

            # Write new row to CSV file
            writer.writerow([name, income])

def excelPie():
    '''
    This function reads CSV data and creates an Excel pie chart.
    '''

    names = []
    incomes = []

    # Read data from CSV
    with open(file_path, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            names.append(row[0])
            incomes.append(int(row[1]))

    wb = Workbook()
    ws = wb.active

    # Add headers
    ws.append(["Name", "Income"])

    # Add data rows
    for i in range(len(names)):
        ws.append([names[i], incomes[i]])


    # Create Pie Chart
    pie = PieChart()

    # Reference income data (numeric values)
    data = Reference(ws,min_col=2,min_row=1,max_row=len(names)+1)

    # Reference names (labels)
    labels = Reference(ws,min_col=1,min_row=2,max_row=len(names)+1)

    # Add data to chart
    pie.add_data(data, titles_from_data=True)

    # Add labels to chart
    pie.set_categories(labels)

    # Set chart title
    pie.title = (f"{student_id} {today}")

    # Add chart to worksheet
    ws.add_chart(pie, "D1")

    # Save Excel file
    wb.save("final.xlsx")


def verticalBar():
    '''
    This function creates a vertical bar chart using matplotlib.
    '''

    names=[]
    incomes=[]

    # Read CSV file
    with open(file_path, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            names.append(row[0])
            incomes.append(int(row[1]))

    # Create bar graph
    plt.figure()
    plt.bar(names, incomes)

    # Title
    plt.title(f"{student_id} {today}")

    plt.xlabel("Names")
    plt.ylabel("Income")

    plt.xticks(rotation=45)

    plt.show()


askUser()
askIncome()
excelPie()
verticalBar()
