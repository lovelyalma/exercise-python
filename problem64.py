import re

def make_slug(name):
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", name)
    slug = re.sub(r"-+", "-", slug)             
    slug = slug.strip("-")                   
    return slug.lower()


print(make_slug("hello world"))        
print(make_slug("hello world!"))       
print(make_slug("--hello- world--"))   
