import Arithematic as AR


def main():
    Value1 = int(input("Enter first No :"))
    Value2 = int(input("Enter second No :"))

    iRet = AR.Addition(Value1, Value2)
    print("Addition is :",iRet)

    iRet = AR.Substraction(Value1, Value2)
    print("Substraction is :",iRet)

if __name__ == "__main__":
    main()







