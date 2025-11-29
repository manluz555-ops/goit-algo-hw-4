import timeit
import matplotlib.pyplot as plt

# Реалізація insertion sort
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key
    return arr

# Реалізація merge sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr)//2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:]); result.extend(right[j:])
    return result

# Масиви для тестування
arr15 = [12, 4, 56, 17, 8, 99, 23, 45, 67, 1, 34, 78, 90, 11, 29]
arr30 = [87, 12, 45, 67, 23, 89, 34, 56, 90, 11, 78, 99, 1, 4, 29,
         65, 32, 18, 73, 41, 27, 52, 84, 39, 71, 6, 14, 22, 95, 60]

sizes = {"15 елементів": arr15, "30 елементів": arr30}
results = {"Insertion Sort": [], "Merge Sort": [], "Timsort": []}

# Замір часу
for name, arr in sizes.items():
    results["Insertion Sort"].append(timeit.timeit(lambda: insertion_sort(arr.copy()), number=1000))
    results["Merge Sort"].append(timeit.timeit(lambda: merge_sort(arr.copy()), number=1000))
    results["Timsort"].append(timeit.timeit(lambda: sorted(arr.copy()), number=1000))

# Побудова графіка
labels = list(sizes.keys())
x = range(len(labels))

plt.figure(figsize=(8,5))
for algo, times in results.items():
    plt.plot(x, times, marker='o', label=algo)

plt.xticks(x, labels)
plt.ylabel("Час виконання (секунди)")
plt.title("Порівняння часу сортування на масивах з 15 та 30 елементів")
plt.legend()
plt.grid(True)
plt.show()
