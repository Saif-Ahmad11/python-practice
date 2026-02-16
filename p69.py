# Square of Stars
#                  * * * *
#                  * * * *
#                  * * * *
#                  * * * *

# r=int(input("Enter rows:"))
# c=int(input("Enter columns:"))
# for i in range(1,r):
#     for j in range(c):
#         print("*",end="")
#     print()    




# Right Triangle
# *
# * *
# * * *
# * * * *

# r=int(input("Enter rows:"))

# for i in range(1,r):
#     for j in range(i):
#         print("*",end=" ")
#     print()    




# Inverted Right Triangle

# * * * *
# * * *
# * *
# *

# r=int(input("Enter rows:"))

# for i in range(r,0,-1):
#     for j in range(i):
#         print("*", end=" ")
#     print()    



# Number Triangle
# 1
# 1 2
# 1 2 3
# 1 2 3 4


# r=int(input("Enter rows:"))

# for i in range(1,r):
#     for j in range(1,i+1):
#         print(j, end=" ")
#     print()    



# Same Number Triangle

# 1
# 2 2
# 3 3 3
# 4 4 4 4

# r=int(input("Enter rows:"))

# for i in range(1,r):
#     for j in range(1,i+1):
#         print(i,end=" ")
#     print()    





# Pyramid ⭐

#    *
#   * *
#  * * *
# * * * *

# r=int(input("Enter rows:"))


# for i in range(1,r+1):
#         print(" " * (r-i),end="")
#         print("* " * i)
   


# Inverted Pyramid
# * * * *
#  * * *
#   * *
#    *

# r=int(input("Enter rows:"))

# for i in range(r,0,-1):
#    print(" "*(r-i),end="") 
#    print("* "*i)



# Floyd’s Triangle
# 1
# 2 3
# 4 5 6
# 7 8 9 10

# r=int(input("Enter rows:"))
# n=1
# for i in range(1,r+1):
#     for j in range(i):
#         print(n, end=" ")
#         n+=1
#     print()    



# Binary triangle
# 1
# 0 1
# 1 0 1
# 0 1 0 1

# r= int(input("Enter rows:"))
# for i in range(1,r):
#     for j in range(i):
#         print((i+j)%2, end=" ")
#     print()


# Hollow Square
# * * * * *
# *       *
# *       *
# *       *
# * * * * *

# r=int(input('Enter row:'))

# for i in range(1,r):
#     for j in range(1,r):
#         if i==1 or i==r-1 or j==1 or j==r-1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")   
#     print()        


# Number Pyramid
#    1
#   1 2
#  1 2 3
# 1 2 3 4

# r=int(input("Enter rows:"))

# for i in range(1,r+1):
#         print(" "*(r-i), end="")
#         for j in range(1,i+1):
#              print(j,end=" ")
#         print()     






# 1 2 3 4
# 1 2 3
# 1 2
# 1


# r=int(input("Enter rows:"))

# for i in range(r,0,-1):
#     for j in range(1,i+1):
#         print(j, end=" ")
#     print()    



#    *
#   * *
#  * * *
#   * *
#    *

# r=int(input("Enter rows:"))

# for i in range(r):
#     print(" "*(r-i), end="")
#     print("* "*i)
# for j in range(r,0,-1):
#         print(" "*(r-j), end="")
#         print("* "*j)



# 1 0 1 0
# 0 1 0 1
# 1 0 1 0
# 0 1 0 1

r=int(input("Enter rows:"))

for i in range(r):
    for j in range(r):
        if (i+j)%2==0:
            print("1 ", end=" ")
        else:
            print("0 ", end=" ")    
    print()


for i in range(r):
    for j in range(r):
        print((i + j) % 2, end=" ")
    print()




