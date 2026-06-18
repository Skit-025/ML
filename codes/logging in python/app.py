import logging as lg
lg.basicConfig(
    # filename='app.log',
    # filemode='w',
    level=lg.DEBUG,
    format='%(asctime)s-%(name)s-%(levelname)s-%(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    handlers=[
        lg.FileHandler('app.log'),
        lg.StreamHandler()
    ],
    force=True
)
logger=lg.getLogger("Arithmetic APP")

def add(a,b):
    result=a+b
    logger.debug(f"The addition is happening: {a}+{b}={result}")
    return result 

def subtract(a,b):
    result=a-b
    logger.debug(f"The subtraction is happening: {a}-{b}={result}")
    return result

def multiply(a,b):
    result=a*b
    logger.debug(f"The multiplication is happening: {a}*{b}={result}")
    return result 

def division(a,b):
    try:
        result=a/b
        logger.debug(f"The division is happening: {a}/{b}={result}")
        return result 
    except ZeroDivisionError:
        logger.critical(f"Division by zero attempted: {a}/{b}")
        return None


choice=input("Enter yes if you want to enter the calculator loop:").lower()
if choice=='yes':
    while(choice!='no'):
        option=input("Enter what you want from [add,subtract,multiply,division,exit]:").lower()
        match(option):
            case 'add':
                res=add(a=float(input("Enter the 1st number:")),b=float(input("Enter the 2nd number:")))
                print(res)
            case 'subtract':
                res=subtract(a=float(input("Enter the 1st number:")),b=float(input("Enter the 2nd number:")))
                print(res)
            case 'multiply':
                res=multiply(a=float(input("Enter the 1st number:")),b=float(input("Enter the 2nd number:")))
                print(res)
            case 'division':
                res=division(a=float(input("Enter the 1st number:")),b=float(input("Enter the 2nd number:")))
                print(res)
            case 'exit':
                choice='no'
            case _:
                print("Something went wrong or may be invalid input!!")