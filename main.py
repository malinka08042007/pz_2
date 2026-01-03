from functions import get_functions
from visualization import show_table, plot_graph
def main():
    print("="*60)
    print("ВЫЧИСЛЕНИЕ И ВИЗУАЛИЗАЦИЯ ФУНКЦИЙ")
    print("="*60) 
    # Получаем список функций
    functions = get_functions()  
    # Показываем меню
    print("\nВЫБЕРИТЕ ФУНКЦИЮ:")
    for num, (name, _) in functions.items():
        print(f"{num}. {name}")
    
    # Выбор функции
    while True:
        try:
            choice = int(input("\nВведите номер функции: "))
            if choice in functions:
                func_name, func = functions[choice]
                break
            else:
                print("Ошибка: выберите номер из списка")
        except ValueError:
            print("Ошибка: введите число")
    
    # Ввод параметров
    print("\nВВЕДИТЕ ПАРАМЕТРЫ:")
    
    while True:
        try:
            a = float(input("Начало интервала (a): "))
            b = float(input("Конец интервала (b): "))
            
            if a > b:
                print("a должно быть меньше b. Меняю местами...")
                a, b = b, a
            
            step = float(input("Шаг (step): "))
            
            if step <= 0:
                print("Шаг должен быть > 0")
                continue
                
            if step > (b - a):
                print("Шаг слишком большой! Уменьшаю...")
                step = (b - a) / 10
                
            break
        except ValueError:
            print("Ошибка: введите число")
    
    # Создаем список значений X
    print("\n" + "="*60)
    print(f"ВЫЧИСЛЕНИЕ ФУНКЦИИ: {func_name}")
    print(f"Интервал: [{a}, {b}], шаг: {step}")
    print("="*60)
    
    x_values = []
    current = a
    while current <= b + 1e-10:  # Небольшой запас для float
        x_values.append(round(current, 10))
        current += step
    
    # Вычисляем значения Y
    y_values = []
    for x in x_values:
        y = func(x)
        y_values.append(y)
        print(f"f({x:.3f}) = {y:.4f}")
    
    # Статистика
    print(f"\nСтатистика:")
    print(f"Количество точек: {len(x_values)}")
    print(f"Минимальное Y: {min(y_values):.4f}")
    print(f"Максимальное Y: {max(y_values):.4f}")
    print(f"Среднее Y: {sum(y_values)/len(y_values):.4f}")
    
    # Показываем таблицу
    show_table(x_values, y_values)
    
    # Спрашиваем про график
    answer = input("\nПостроить график? (да/нет): ").lower()
    if answer in ['да', 'д', 'yes', 'y']:
        plot_graph(x_values, y_values, func_name)
    
    # Завершение
    print("\n" + "="*60)
    print("ПРОГРАММА ЗАВЕРШЕНА")
    print("="*60)
    
    # Информация о модулях
    print("\nСозданные модули:")
    print("1. decorators.py - содержит 3 декоратора:")
    print("   - log_decorator (логирование)")
    print("   - check_type_decorator (проверка типа)")
    print("   - time_decorator (измерение времени)")
    print("2. functions.py - содержит 6 математических функций")
    print("3. visualization.py - функции show_table() и plot_graph()")
    print("4. main.py - основная программа")

# Запуск программы
if __name__ == "__main__":
    main()