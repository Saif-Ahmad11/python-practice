#10. Write a python program to create a function random(). This function return random 
#number from 1-10.

import random
def random_num():
 return random.randint(1,10)

s=random_num()
print("RANDOM NUMBER:",s) 