def page_totals(orders):
    totals = {}
    for group, pages in orders:
        if group in totals:
            totals[group] += pages
        else:
            totals[group] = pages
    return totals

n = int(input("Введите число"))
orders_list = []
for _ in range(0, n):
    group_name = input().strip()
    pages_count = int(input().strip())
    orders_list.append((group_name, pages_count))
p = int(input())

totals_dict = page_totals(orders_list)

filtered_groups = []
for group, total_pages in totals_dict.items():
    if total_pages <= p:
        filtered_groups.append((group, total_pages))
filtered_groups.sort(key = lambda x:x[0])
if (not filtered_groups):
    print("Нет")
else:
    for group, total_pages in filtered_groups:
        print(f"{group}: {total_pages}")

