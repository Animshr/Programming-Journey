age=str(10)  #/10
print(type(age))

name='ram   '  #space ni count garxa as a char count
print(len(name))

#import string
#string=string.punctuation
#print(string)

sname='ram'
password_len=sname.count('r')
print(password_len)

#transformation means change 
vname='ram'
result=vname.replace('r','R')#/.replace('m','R')  #('ra','RR') 
print(f"Modified value: {result}")  #('rm','RR') output same aauxa ram nai coz rm sangai xaina 
#maketrans

mname='ram'
results=mname.maketrans('r','R') #'rm','RR'
#{1:a,2:b} --> RaR
print(f"Modified value: {results}") #{name.translate(results)}") --> Ram

print(ord('Z')) #Ascii value 
# A Z 65 90
# a z 97 122
#maketrans le multiple value le single value lai replace/modify garna sakdaina 

username='     ram@gmail.com     '
resultb=username.strip() #left side ma lstrip, right side ma rstrip
print(resultb)

user='python program'
resulta=user.split()
print(resulta) #to join both (''/if bachha ma @ halne vaye '@'.join(result))

language='python'
#startswith endswith find rfind index rindex
phone_number='+977987654321'
resultc=phone_number.startswith('+977') #/.endswith('.jpg') pn='image.jpg'
print(resultc)
#-3 -2 -1
# r  a  m
# 0  1  2
print(phone_number.find('1')) #/.index('M') #find ma khojeko char xaina vane -1 aauxa 
#but index ma crash hunxa 

phone='image.jpg'
resu=phone.rfind('m')-len(phone)
print(resu)

domain_name='ram123@gmail.com'
resus=domain_name[.find('@'):]
print(resus)

#note completed