#take full name as input & print short name

fullname=input("Enter name:").title()
words=fullname.split(" ")
shortname= ""
for n in words[0:len(words)-1]:
    shortname=shortname+n[0]+". "
shortname=shortname+words[-1]
print(shortname)    
