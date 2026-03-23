history = []
while True: 
    
    num1 = int(input("введите число: "))
    num2 = int(input("введите число: "))
    res = 0
    oper = input("какую операцию использовать(+, -, /, *): ")

    if oper == "+":
        res = num1 + num2
    elif oper == "-":
        res = num1 - num2
    elif oper == "/":
        if num2 == 0:
            print("На ноль делить нельзя!")
            continue
        res = num1 / num2
    elif oper == "*":
        res = num1 * num2

    print("Результат: ", res)
    a=input("Хотите продолжишь?(да или нет)-")
    operation_record = f"{num1}{oper}{num2} = {res}"
    history.append(operation_record)
    history
    if a == "да":
        continue
    elif a == "нет":
        print("___История операций___")
        if history:
            i = 1
            for operation in history:
                print(f'{i}. {operation}')
                i += 1
            print(f"\nвсего операций было: {len(history)}")
        else:
            print("Операций не было")
        break
    