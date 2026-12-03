#N2
orig_portions = int(input("Порции по исходному рецепту: "))
req_portions = int(input("Требуемые порции: "))
ing_m = int(input("Масса ингридиента (г): "))

coefficient = req_portions / orig_portions
new_mass = ing_m * coefficient
print("Коэффициент пересчета: ", coefficient)
print("Новая масса: ", new_mass)