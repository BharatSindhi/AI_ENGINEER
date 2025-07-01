'''
For n = 3
  *
 ***
*****

For n = 5
    *
   ***
  *****
 ********
**********

'''

n = int(input("Enter the number: "))
for i in range(1, n+1):
    print(" "* (n-i), end="")
    print("*"* (2*i-1), end="")
    print("")







# n=3 

# for i in range (0,n):
#      for i in range(0,i+1):
#           print("*",end="")

#      print("\r")