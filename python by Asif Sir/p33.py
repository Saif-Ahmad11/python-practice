import os
import random
import math
import datetime


# print("HCF :", math.gcd(2,20))
# print("LCM :", math.lcm(2,20))

# print("Distance from Origin:", math.hypot(4,3))


#opt generator
# otp=""
# for i in range(4):
#     otp+=str(random.randint(0,9))
# print("OTP:", otp)    

#current time
#print(datetime.datetime.now())

# abhi=datetime.datetime.now()
# print(abhi)


lst = os.listdir()
tup=tuple(lst)
pahle = datetime.datetime.now()
for file in tup:
    print(file)
print(pahle)
print(datetime.datetime.now())
print(datetime.datetime.now()-pahle)