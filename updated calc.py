while True:
    def calc(num1 = input("enter the first num: "), mult = input(), num2 = input("enter the sec num: ")):
     if mult == ("+"):
         return float(num1) + float(num2)
     elif mult == ("-"):
         return float(num1) - float(num2)
     elif mult == ("/"):
         return float(num1) / float(num2)
     elif mult == ("*"):
         return float(num1) * float(num2)
     else:
         return print ("i think you wanna sleep, go get some sleep bro")
    print(calc())