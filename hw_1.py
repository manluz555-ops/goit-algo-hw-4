import heapq

def merge_k_lists(lists):
    return list(heapq.merge(*lists))

# Приклад
lists = [[1, 4, 2, 12, 5], [1, 3, 8, 10, 4], [2,8, 25, 6]]
merged_list = merge_k_lists(lists)
print("Відсортований список:", merged_list)

