firstname='raman'
print('My name is '+firstname)
print('My name is',firstname)
print(f'{firstname}')
print(firstname)
print('My {firstname} name {0} is {firstname}'.format\
      ('ram',20,30,40,firstname='raman'))
print('My {4} name {0} is {4}'.format('ram',20,30,40,firstname))

#My name is sunil kc and i am 30 years old and i love python programming
print('My name is {1} {3} and i am {2} years old and i love {program}'\
      .format('python','sunil',30,'kc',program='programming'))

#\ coz scroll garera herna garo hunxa so next line ma aauxa 

name='ram'   #immutable (one time only)
print(type(name))
result=name.upper()
rs=name.lower()
print(result)
print(rs)

sname='python programming'
res=sname.title()
print(res)

vname='python' #always count this character for giving \line spacing like python+how much space
re=vname.center(8,'*')  #symbol * is used coz we dk how much space has been added
print(re)   #center(10,'**') rakhna mildaina but we can keep * replace ma $ others

mname='7'
resu=mname.zfill(10)   #zfill/rjust
print(resu)

bname='5'
resul=bname.ljust(10,'0')   #ljust
print(resul)

#note completed