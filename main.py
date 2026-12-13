# Main program importing and using mymath module
import mymath
print("1.Factorial")
print("2.Check Prime Number")
print("3.Reverse Number")
choice=int(input("Enter your choice:"))
if choice==1:
    n=int(input("Enter the number:"))
    print("Factorial=",mymath.factorial(n))
elif choice==2:
    n=int(input("Enter the number:"))
    if mymath.is_prim(n):
        print("It is a prime number")
    else:
        print("It is not a prime number")
elif choice==3:
    n=int(input("Enter the number:"))
    print("Reverse number=",mymath.reverse_number(n))
else:
    print("Invalid choice")
