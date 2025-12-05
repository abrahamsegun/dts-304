import csv
import time


# Load product_ids from cust_table csv file
product_ids = []
with open('cust_table.csv', newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile, delimiter='\t')
    product_ids.append(['Product ID'])

# ------------------------------
# Sequential Search
# ------------------------------
def sequential_search(arr, target):
    for i, val in enumerate(arr):
        if val == target:
            return i
    return -1

search_target = 'P5567'

start = time.time()
index_seq = sequential_search(product_ids, search_target)
end = time.time()
print(f"Sequential Search: {search_target} found at index {index_seq}, time: {end-start:.8f} sec")
