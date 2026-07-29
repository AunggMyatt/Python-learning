# nums=[1,2,3,4,5,6,7,8,9,10]
# def even(num):
#     return (num%2)==0

# evenNums=list(filter(even,nums))
# print(evenNums);

#### comprehension way

# nums=[1,2,3,4,5,6,7,8,9,10]

# nums=[num for num in nums if (num%2)==0]
# print(nums);

#### for loop

# nums=[1,2,3,4,5,6,7,8,9,10]

# evenNums=[]

# for num in nums:
#     if (num%2)==0:
#         evenNums.append(num);
# print(evenNums);

#### Using lambda in filter function

nums=[1,2,3,4,5,6,7,8,9,10]

evenNums=list(filter(lambda num:(num%2)==0,nums))
print(evenNums);
