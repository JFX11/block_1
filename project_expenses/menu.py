expenses = []


def add(category, quantity, price):
    if type(category) is not str:
        raise ValueError('Неверное имя')
    if type(quantity) is not int or quantity < 1:
        raise ValueError('Количество должно быть положительным целым числом')
    if type(price) is not int or price < 0:
        raise ValueError('Стоимость должна быть целым положительным числом')
    
    if not expenses:
        expenses.append({category: quantity*price})
    else:
        for date in expenses:
            if category in date:
                date[category] = date.get(category) + quantity*price
        
        
def list_expenses():
    return expenses

if __name__ == "__main__":
    
    print('\nДля добавления расходов введите: add.\n Для отображения покупок введите: list\n Для выхода из программы введите: exit\n\n')
    
    while n:= input('Введите команду: '):
        match n.lower():
            case 'add':
                print('add')
                category = input("Введите кат: ")
                quantity = int(input("Введите количество: "))
                price = int(input("Введите затраченую сумму: "))
                try:
                    add(category, quantity, price)
                    print('Данные успешно добавлены')
                except ValueError:
                    print('Введите данные еще раз')
                    n = 'add'
                    continue
                
            case 'list':
                print(list_expenses())
                
            case 'exit':
                print("Программа завершена")
                break