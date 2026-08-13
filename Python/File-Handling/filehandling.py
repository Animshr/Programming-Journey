# with open('a.txt') as file:
#     result = file.readlines()
# print(result)     # yo garda .....\n aauxa 

# with open('a.txt') as file:
#     result = file.readlines()
#     for x in result:      #yo garda sab ko name line by line aauxa
#         x=x.strip('\n')
#         print(x)

#readline garda only first word matra aauxa vane readline ma sab aauxa

# import linecache
# line=linecache.getline('a.txt',3)   #3rd line ko text aauxa
# print(line)

#copying file a.txt to b.txt
with open('a.txt') as file:
    result = file.readlines()
with open('b.txt','w') as file2:
    for x in result:
        file2.write(x)
#readlines garda sabai line aauxa ani tyo list ma rakhxa    