def calculate_product(my_tuple):
    # 1. Start with a "result" of 1 (multiplying by 0 would keep everything at 0!)
    result = 1
    
    # 2. Go through every number in the tuple one by one
    for num in my_tuple:
        result = result * num
        
    return result

# The tuples from Rose's story
tup1 = (4, 3, 2, 2, -1, 18)
tup2 = (2, 4, 8, 8, 3, 2, 9)

# 3. Print the final answers
print("Product of tup1:", calculate_product(tup1))
print("Product of tup2:", calculate_product(tup2))
