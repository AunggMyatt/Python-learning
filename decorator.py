
# def greet(fun):
#     def wrapper():
#         #before
#         print('hello')
#         fun()
#         #after
#         print('good bye')

#     return wrapper

# @greet
# def sayName():
#     print('hlaing min than')

# sayName();


#### with parameters

def greet(fun):
    def wrapper(name):
        #before
        print('hello')
        fun(name)
        #after
        print('good bye')
    return wrapper

@greet
def sayName(name):
    print(name)

sayName('aung aung')