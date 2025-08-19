
import sys
import inspect

def main():
    if len(sys.argv) < 2:
        print("Usage: python mydoc.py <module>")
        sys.exit(1)

    module_name = sys.argv[1]
    module = __import__(module_name)

    print(f"Help on module {module_name}:\n")
    print("DESCRIPTION")
    print(module.__doc__)
    print("\nFUNCTIONS")

    for name in dir(module):
        obj = getattr(module, name)
        if inspect.isfunction(obj):
            print(f"{name}()")
            if obj.__doc__:
                print(f"    {obj.__doc__.splitlines()[0]}")

if __name__ == "__main__":
    main()
