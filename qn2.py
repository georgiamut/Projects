import random

def generate_datasets():

    sizes = [100, 500, 1000, 2000, 10000]
    datasets = {}

    for n in sizes:
        datasets[n] = {}

        random_list = [random.randint(0, n * 10) for _ in range(n)]
        datasets[n]['random'] = random_list

        sorted_list = sorted(random_list.copy())
        datasets[n]['sorted'] = sorted_list

        reverse_list = sorted_list[::-1]
        datasets[n]['reverse'] = reverse_list

    return datasets
all_data = generate_datasets()
worst_case_1000 = all_data[1000]['reverse']

print(f"Generated datasets for sizes: {list(all_data.keys())}")
print(f"Conditions available per size: {list(all_data[100].keys())}")