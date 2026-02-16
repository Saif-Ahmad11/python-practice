#Decimal to binary,octal,hexadecimal

n=int(input("Enter a number:"))
print("Binary format:", bin(n).replace("0b",""))
print("Octal format:", oct(n).replace("0o",""))
print("Hetadecimal format:", hex(n).replace("0x",""))

print("Binary =", bin(n)[2:])        # it gives from 3rd digits
print("Octal =", oct(n)[2:])
print("Hexadecimal =", hex(n)[2:])