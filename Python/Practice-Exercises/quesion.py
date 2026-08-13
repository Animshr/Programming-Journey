#WAP that asks the user for their full name and then prints a clean, formatted username.
#Ask the user: "Enter your full name:"
#Take the input(e.g. " Laxman devKota ")
name=input("Enter your name:").lower()
print_name=name.split()
print('_'.join(print_name))

#Secret Code Converter
#Ask the user: Enter your secret pass
#All letters-->lowercase
sname=input("Enter your secret pass: ").lower()
abc=sname.replace("a","@").replace("e","3").replace("i","!").replace("o","0") \
.replace("s","$")
print(abc+"0##9")
result=sname.maketrans('aeios','@3!0$')
print(f'Your secret pass: {sname.translate(result)}0##9')

#Email Username Extractor
#Ask the user for their full email --> extract and clean just the username part.
#E.g=  laxman.kc123@gmail.com
#Your username: laxmankc123

email = input("Enter your full email: ")
username = email.split('@')[0].strip().replace(".", "")
print(f"Your username: {username}")

#note completed