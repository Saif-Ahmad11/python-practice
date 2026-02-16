# space counting
ch=0
ws=0
sent=input("Enter a line:")
for c in sent:
    if c==" ":
        ws+=1
    else:
        ch+=1 
print("Total charecter:",ch,"Total spaces:",ws)           
 

characters = []
for c in sent:
    if not c.isspace():
        characters.append(c)
print(characters)        
