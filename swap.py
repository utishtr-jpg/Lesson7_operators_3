#start

print("This program will swap the numbers the user inputs.")

a=int(input("Please enter a number:"))
b=int(input("Please enter a number:"))
c=int(input("Please enter a number:"))

print("Your numbers before swapping are",a,b,"and",c)
print("Using format: Your numbers before swapping are a {} b {} c {}".format(a,b,c))
a,b,c = b,c,a

print("After swapping, the first number is ",a,"The second number is ",b,"and third is",c)
print("using format, the numbers after the swap are a {} b {} c {}".format(a,b,c))
#end