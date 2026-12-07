print("=== Simple calculator ===")

while True:
   a= float(input("Enter first number:"))
   b= float(input("Enter second number:"))
   op= input("Choose operation (+,-,*,/):")

   if op == "+":
      print("Result :",a+b)
   elif op == "-":
      print("Result :",a-b)
   elif op == "*":
      print("Result:",a*b)
   elif op == "/":
      if b == 0:
        print("Error: cannot divide by zero")
      else:
        print("Result:",a/b)
   else:
    print("Invalid operation")
   again = input("Calculate again? (y/n):")
   if again.lower() != "y":
    print("Goodbye!")
    break 
