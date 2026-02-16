#5. Write a python program to compute gross salary based on following parameters:- 
#Basic Salary HRA DA 
#1-4000 10% 50% 
#4001-8000 15% 60% 
#8001-12000 20% 70% 
#More than 12000 25% 80% 
 
#gs=bs+hra+da


def gs(bs):
 if bs<=4000:
  hra= bs*10/100
  da=bs*50/100
  print("Gross Salary:",bs+hra+da)
 elif bs>4000 and bs<8000:
  hra= bs*15/100
  da=bs*60/100
  print("Gross Salary:",bs+hra+da)
 elif bs>8000 and bs<12000:
  hra= bs*20/100
  da=bs*70/100
  print("Gross Salary:",bs+hra+da)
 else:
  hra= bs*25/100
  da=bs*80/100
  print("Gross Salary:",bs+hra+da)

bs= eval(input("Enter basic salary:"))
gs(bs)
  
  

 