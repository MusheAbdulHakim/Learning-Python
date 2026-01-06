from collections import Counter
X = int(input().strip())
shoe_sizes = input().strip().split()
N = int(input().strip())

total = 0
if len(shoe_sizes) == X:
    shoe_count = Counter(shoe_sizes)
    for i in range(N):
        customer_shoe_sizes_price = (input().strip().split())
        if len(customer_shoe_sizes_price) == 2:
            shoe = customer_shoe_sizes_price[0]
            amount = int(customer_shoe_sizes_price[1])
            shoe_exist = shoe_count[shoe] > 0
            if shoe_exist:
                total += amount
                shoe_count[shoe] -= 1


print(total)


            


