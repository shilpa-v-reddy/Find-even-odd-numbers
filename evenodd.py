def isEven(number):
    if (number%2==0):
        return True
    else:
        return False
    
def invoke_isEven():
    input = 101
    result = isEven(input)

    if result:
        print(f"{input} is even")
    else:
        print(f"{input} is odd")

invoke_isEven()