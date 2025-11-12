import pandas as pd
def website_analytics(first_day_file, second_day_file):
    try:
        first_day = pd.read_csv(first_day_file)
    except FileNotFoundError:
        print("Couldn't find the first file.")
        return
    
    try:
        second_day = pd.read_csv(second_day_file)
    except FileNotFoundError:
        print("Couldn't find the second file.")
        return

    first_day_products = first_day.groupby('user_id')['product_id'].apply(set)
    second_day_products = second_day.groupby('user_id')['product_id'].apply(set)

    users = sorted(set(first_day_products.index.tolist()) | set(second_day_products.index.tolist()))

    both_days_info = {}
    second_day_info = {}

    for user in users:
        both_days = (first_day_products[user] & second_day_products[user])
        both_days_info[user] = both_days

        second_day_only = second_day_products[user] - first_day_products[user]
        second_day_info[user] = second_day_only
    
    print('Visited both days:')
    for u in both_days_info:
        print(f'{u}: {both_days_info[u]}')
    print('\nVisited only on second day:')
    for u in second_day_info:
        print(f'{u}: {second_day_info[u]}')

def test():
    website_analytics('visits.csv', 'visits_day2.csv')

if __name__=='__main__':
    website_analytics('', '') # <- add your files here