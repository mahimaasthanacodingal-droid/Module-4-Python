a=int(input("Enter first number of range: "))
b=int(input("Enter last number of range: "))
l1=list(range(a,b+1))
print("Original list is: ",l1)

for n in l1:
    sqrlist=[n ** 2 for n in l1]
    even_list = [n for n in sqrlist if n % 2 == 0]
    odd_list = [n for n in sqrlist if n % 2 != 0]
print("Squared list: ", sqrlist)
print(f"Even squared numbers: {even_list}")
print(f"Odd squared numbers: {odd_list}")
