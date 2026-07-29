# nums=[2,5,6,7,8.9,10]
# def mapFunction(num):
#     return num*2

# nums=list(map(mapFunction,nums))
# print(nums);

# nums=[2,5,6,7,8,9,10]
# def mapFunction(num):
#     return num*2

# nums=list(map(mapFunction,nums))
# print(nums);

nums=[2,5,6,7,8,9,10]
def mapFunction(num):
    return num*2;

nums=list(map(mapFunction,nums))
print(nums);

#### Comprehension way

# nums=[2,5,6,7,8.9,10]

# nums=[num*2 for num in nums]
# print(nums);

# nums=[2,5,6,7,8,9,10]

# nums=[num*2 for num in nums]
# print(nums);

#### Using lambda in map function

# nums=[2,5,6,7,8,9,10]

# double_even_price=list(map(lambda num:num*2,nums))
# print(double_even_price);

