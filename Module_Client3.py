from Arithematic import Addition,Substraction

def main():
    Value1 = int(input("Enter first No :"))
    Value2 = int(input("Enter second No :"))

    iRet = Addition(Value1, Value2)
    print("Addition is :",iRet)

    iRet = Substraction(Value1, Value2)
    print("Substraction is :",iRet)

if __name__ == "__main__":
    main()







