def factorial(x):
    my_list = []
    
    for i in range(x ):
        if i != 0:
            my_list.append(i)
    my_list.reverse()
    
    factorial = x
    for elt in my_list:
        factorial = factorial * elt
    print(f"The factorial of the number enter is {factorial}")

print(factorial(4)) 