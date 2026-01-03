"""
Модуль для визуализации результатов
"""

def show_table(x_list, y_list):
    """
    Функция 1: вывод таблицы X, Y
    """
    print("\n" + "="*50)
    print("ТАБЛИЦА ЗНАЧЕНИЙ")
    print("="*50)
    
    # Заголовок
    print("Индекс |      X      |      Y")
    print("-"*50)
    
    # Данные
    for i, (x, y) in enumerate(zip(x_list, y_list)):
        print(f"{i:6d} | {x:10.4f} | {y:10.4f}")
    
    print("="*50)
    print(f"Всего точек: {len(x_list)}")

def plot_graph(x_list, y_list, function_name=""):
    """
    Функция 2: построение графика
    """
    # ВАЖНО: эти строки должны быть ДО import matplotlib.pyplot
    import matplotlib
    matplotlib.use('TkAgg')  # Используем Tkinter для окон
    
    print(f"\nПостроение графика функции: {function_name}")
    
    try:
        import matplotlib.pyplot as plt
        
        # Создаем график
        plt.figure(figsize=(10, 6))
        
        # Рисуем линию и точки
        plt.plot(x_list, y_list, 'b-', linewidth=2, label=function_name)
        plt.plot(x_list, y_list, 'ro', markersize=4)
        
        # Настройки
        plt.title(f"График функции: {function_name}")
        plt.xlabel("X")
        plt.ylabel("Y")
        plt.grid(True, alpha=0.3)
        plt.legend()
        
        # Показать
        plt.show()
        print("График построен успешно!")
        
    except ImportError:
        print("Библиотека matplotlib не установлена!")
        print("Установите: pip install matplotlib")