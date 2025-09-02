code = {'Codingal' : 3, 'is' : 2, 'best' : 2, 'for' : 2, 'coding' : 1 }

print("\n\n{'Codingal' : 3, 'is' : 2, 'best' : 2, 'for' : 2, 'coding' : 1 }")

num = int(input("Enter a number from this list to check the frequency of it :  "))

count = 0

if num == 2:
    for key in code:
        if code[key] == 2:

            count = count + 1
                        
    print(count)

if num == 3:
    for key in code:
        if code[key] == 3:

            count = count + 1
                        
    print(count)
        

if num == 1:
    for key in code:
        if code[key] == 1:

            count = count + 1
                        
    print(count)
        

