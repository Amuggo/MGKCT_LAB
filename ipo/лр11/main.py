import pickle
import random
from openpyxl import Workbook
from openpyxl.styles import Font

DAYS = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]


def task1():
    sales = []
    for day in DAYS:
        count = random.randint(5, 30)
        revenue = count * random.randint(10, 50)
        sales.append({"day": day, "count": count, "revenue": revenue})

    with open("sales.bin", "wb") as file:
        pickle.dump(sales, file)
    print("Данные записаны в бинарный файл sales.bin.")


def task2():
    with open("sales.bin", "rb") as file:
        loaded_sales = pickle.load(file)
    print("Данные прочитаны из бинарного файла sales.bin:")

    for item in loaded_sales:
        print(f"{item['day']}: товаров - {item['count']}, выручка - {item['revenue']}")

    total_count = sum(item["count"] for item in loaded_sales)
    total_revenue = sum(item["revenue"] for item in loaded_sales)
    max_day = max(loaded_sales, key=lambda x: x["revenue"])

    print(f"Общее количество продаж: {total_count}")
    print(f"Общая выручка: {total_revenue}")
    print(f"День с максимальной выручкой: {max_day['day']} ({max_day['revenue']})")


def task3():
    wb = Workbook()
    ws = wb.active
    ws.title = "Продажи"

    ws.append(["День", "Количество товаров", "Выручка"])
    for cell in ws[1]:
        cell.font = Font(bold=True)

    for day in DAYS:
        c = random.randint(5, 30)
        r = c * random.randint(10, 50)
        ws.append([day, c, r])

    ws.column_dimensions["A"].width = 18
    ws.column_dimensions["B"].width = 22
    ws.column_dimensions["C"].width = 15
    wb.save("sales.xlsx")


def task4():
    with open("sales.bin", "rb") as file:
        bin_data = pickle.load(file)

    wb = Workbook()
    ws = wb.active
    ws.title = "Продажи за неделю"

    ws.append(["День", "Количество товаров", "Выручка"])
    for cell in ws[1]:
        cell.font = Font(bold=True)

    for item in bin_data:
        ws.append([item["day"], item["count"], item["revenue"]])

    best_day = max(bin_data, key=lambda x: x["revenue"])
    ws.append(["ИТОГО", "=SUM(B2:B8)", "=SUM(C2:C8)"])
    ws.append([f"Макс. выручка ({best_day['day']})", "=MAX(C2:C8)"])

    for cell in ws[9]:
        cell.font = Font(bold=True)

    ws.column_dimensions["A"].width = 28
    ws.column_dimensions["B"].width = 22
    ws.column_dimensions["C"].width = 15

    wb.save("sales.xlsx")


if __name__ == "__main__":
    task1()
    task2()
    task3()
    task4()
