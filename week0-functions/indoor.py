def my_function():
    name = input("What is your name ? ")
    return name

def main():
    name = my_function()
    print("Hi, " + name.strip().lower())

main()



