'''
Is_raing = input("Який номер тижня?")
if Is_raing == '1':
    print("Понеділок")
elif Is_raing == '2':   
    print("Вівторок")
elif Is_raing == '3': 
    print("Середа")
elif Is_raing == '4':   
    print("Четвер")
elif Is_raing == '5':   
    print("П'ятниця")   
elif Is_raing == '6':
    print("Субота")
elif Is_raing == '7':   
    print("Неділя") 
    
Is_raing = input("Який номер місяця?")
if Is_raing == '1':
    print("Січень")
elif Is_raing == '2':   
    print("Лютий")
elif Is_raing == '3':
    print("Березень")
elif Is_raing == '4':
    print("Квітень")
elif Is_raing == '5':
    print("Травень")
elif Is_raing == '6':
    print("Червень")
elif Is_raing == '7':
    print("Липень")
elif Is_raing == '8':
    print("Серпень")
elif Is_raing == '9':
    print("Вересень")
elif Is_raing == '10':
    print("Жовтень")
elif Is_raing == '11':
    print("Листопад")
elif Is_raing == '12':
    print("Грудень")
    
price = float(input("Введіть суму покупки: "))
age = int(input("Введіть ваш вік: "))

if age < 18:
    discount = 0.10
elif age <= 60:
    discount = 0.05
else:
    discount = 0.15

final_price = price - price * discount
print("Сума до оплати:", final_price)

price = float(input("Введіть оцінки з предметів: "))
subject1 = float(input("Географiя: "))
subject2 = float(input("Математика: ")) 
subject3 = float(input("Фiзика: "))
subject4 = float(input("Хiмiя: ")) 
subject5 = float(input("Бiологiя: "))
price = float(input("Введіть суму покупки: "))
average = (subject1 + subject2 + subject3 + subject4 + subject5) / 5
print("Середня оцінка:", average)

ocinka1 = int(input("Введіть оцінку з першого фізики: "))
ocinka2 = int(input("Введіть оцінку з другого математики: "))
ocinka3 = int(input("Введіть оцінку з укр мови: "))
ocinka4 = int(input("Введіть оцінку з бiологii: "))
ocinki = [ocinka1, ocinka2, ocinka3, ocinka4]

if any(oc < 3 for oc in ocinki):
    print("Студент не допускається до іспиту.")
elif all(oc >= 4 for oc in ocinki):
    print("Студент допускається до іспиту з відзнакою.")
else:
    print("Студент допускається до іспиту.")
'''