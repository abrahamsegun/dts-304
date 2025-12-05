import csv
import time

# Load product_ids from cust_table csv file
product_ids = []
with open('cust_table.csv', newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile, delimiter=',')
    for row in reader:
        product_ids.append(row['Product ID'])


# print(product_ids[:5])

# ------------------------------
# Binary Search
# ------------------------------

def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

# Sort product IDs for binary search
sorted_products = sorted(product_ids)

search_target = 'P5567'

start = time.time()
index_bin = binary_search(sorted_products, search_target)
end = time.time()
print(f"Binary Search: {search_target} found at index {index_bin}, time: {end-start:.8f} sec")
