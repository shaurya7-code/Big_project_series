print('=========:- Mega Project -:============')
print('=========:- WELCOME :-==============')
print('======:- RATE OUT OF 10 :-==============')
print('====:- This project contains four parts :-======')
print('1 - Simple Series Range')
print('2 - Even Number Series')
print('3 - Odd Number Series')
print('4 - Even and Odd Number Series')

choice = int(input('\nENTER YOUR CHOICE (1-4): '))

if choice == 1:
    start = int(input("Enter starting number: "))
    end = int(input("Enter ending number: "))

    print("\nSimple Series:")
    import pandas as pd
    a=[x for x in range (start,end+1)]
    b=pd.Series(a)
    print(b)
    

elif choice == 2:
    start = int(input("Enter starting number: "))
    end = int(input("Enter ending number: "))

    print("\nEven Number Series:")
    import pandas as pd

    x = [i for i in range(start, end + 1) if i % 2 == 0]
    y = pd.Series(x)

    print(y)

elif choice == 3:
    start = int(input("Enter starting number: "))
    end = int(input("Enter ending number: "))

    print("\nOdd Number Series:")
    import pandas as pd

    x = [i for i in range(start, end + 1) if i % 2 != 0]
    y = pd.Series(x)

    print(y)
elif choice == 4:
    start = int(input("Enter starting number: "))
    end = int(input("Enter ending number: "))

    import pandas as pd

    even = [i for i in range(start, end + 1) if i % 2 == 0]
    odd = [i for i in range(start, end + 1) if i % 2 != 0]

    b = pd.DataFrame({
        "Even": pd.Series(even),
        "Odd": pd.Series(odd)
    })

    print(b)
    
else:
    print("Invalid Choice! Please select between 1 and 4.")
