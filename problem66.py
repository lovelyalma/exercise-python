import re

def is_valid_phone(number):
    pattern = re.compile(r"^\+?\d{1,3}?[-.\s]??\(?\d{1,4}?\)?[-.\s]??\d{1,9}$")
    return bool(pattern.match(number))

print(is_valid_phone("+33 6 12 34 56 78")) 
print(is_valid_phone("0612345678"))        
print(is_valid_phone("123-4567"))          
print(is_valid_phone("abc123"))             
