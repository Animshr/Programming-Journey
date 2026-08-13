# print('='*60)
# a=input("Input your tagline: ").strip()
# print(a.center(50).title())
# print('='*60)

# print('*'*30)
# a=input("Your maskedpassword: ").strip()
# b=a[0]+"*"*(len(a)-2)+a[-1]
# print(f'Your masked password: {b}')
# print('*'*30)

# a[0]+"*"*(len(a)-2)+a[-1] First and last
# a[0]+a[1]"*"*(len(a)-2) First two letters
# "*"*(len(a)-2)+a[-2]+a[-1]  Last two letters 

# a=input("Enter your url: ").lower().strip()
# b=a.replace("http://","").replace("https://","").replace("www.","")\
#     .replace(" ","")
# print(b)

data=(10,20,'program')
print(data)
print(type(data))