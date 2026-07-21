def upper_triangle(n):
    for i in range(1,n+1):
        spaces = " " * (n-i)
        stars = "*" * (2*i-1)
        print(spaces+stars)

def lower_triangle(n):
    for i in range(n-2,-1,-1):
        print(" "*(n-i-1)+"*"*(2*i+1))

n = int(input("Enter a number:"))


upper_triangle(n)
lower_triangle(n)




