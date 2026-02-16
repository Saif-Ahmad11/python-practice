# Decision Control(if-elif)

t=float(input("Enter Temparature: "))
if t<=0:
	print("Freezing weather")
elif 0<t<=10:
	print("VEry Cold weather")
elif 10<t<=20:
	print("Cold Weather")
elif 20<t<=30:
	print("Normal weather")
elif 30<t<=40:
	print("Hot")
elif 40<t:
	print("Very Hot")
	