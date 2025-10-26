def find_min_max(arr):
    """
    Знаходить мінімальний та максимальний елементи в масиві, 
    використовуючи метод 'розділяй і володарюй' (рекурсивно).

    Args: 
        arr: Список чисел.
    Returns:
        Кортеж (мінімальний_елемент, максимальний_елемент).
    """
    n = len(arr)

    # Базові випадки:
    if n == 1:
        return (arr[0], arr[0])
    
    if n == 2:
        if arr[0] < arr[1]:
            return (arr[0], arr[1])
        else:
            return (arr[1], arr[0])

    # Знаходимо середину масиву
    mid = n // 2
    
    # Рекурсивно знаходимо min/max у лівій та правій половинах
    min1, max1 = find_min_max(arr[:mid])
    min2, max2 = find_min_max(arr[mid:])
    
    # Знаходимо мінімальне та максимальне значення
    final_min = min(min1, min2)
    final_max = max(max1, max2)

    # Повертаємо результат
    return (final_min, final_max)


# Приклад використання:
my_array = [3, 1, 4, 1, 5, 9, 2, 6]
result = find_min_max(my_array)
minimum, maximum = result

print(f"Масив: {my_array}")
print(f"Мінімальний елемент: {minimum}") 
print(f"Максимальний елемент: {maximum}") 
print(f"Результат (кортеж): {result}") 