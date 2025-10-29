numbers = [1,2,3,4,5,6]
# map() - har element par function apply karta hai
# Syntax -  map(function, iterable) 

# Example 1: Square each number using map + lambda 
squares = list(map(lambda n: n ** 2, numbers))
print("Squares using map()", squares)

# Example 2: Convert list of strings to uppercase 
names = ["deepanshu", "amit", "praveen"]
upper_name = list(map(lambda name: name.capitalize(), names))
print("Capitalize names:", upper_name)

# filter() - sirf wahi element return kerta hai jo condition pass karte hai
# Syntax - fileter (function, iterable)

# Example 3: Filter names starting with 'A'
names = ["aman", "deepanhsu", "ankit", "alisha"]
a_names = list(filter(lambda name: name.startswith('a'), names))
print("Names start with 'a':", a_names)

# Combined Example: map + filter together 
# get square of even numbers only 
even_squares = list(map(lambda n: n ** 2, filter(lambda n: n % 2 == 0, numbers)))
print("Even square numbers:", even_squares)
