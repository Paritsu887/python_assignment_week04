# def great(name) :
#     message = f"Hello, {name}!"
#     return message
# print(great(""))

# def linear(x):
#     m = 2
#     c = 0
#     y = m*x+c
#     return y 

# x=10

# def just_print_it(x):
#     print(f"Hej!! I am {x}")

# def just_print_without_input():
#     print(f"Heji!")

# just_print_it("wee")
# y = linear(5)
# print(y)

# def add(x, y):
#     return x + y
# add = lambda x, y: x + y
# linear = lambda x: x*10 +2
# print(add(1, 2))
# print(linear(2))

numbers = [1, 2, 3, 4, 5]
square_func = lambda x: x*x
is_even = lambda x: x % 2 == 0 #return True
print(is_even(4))
sqs = list(map(square_func, numbers))
print(sqs)
print(list(filter(is_even, numbers)))