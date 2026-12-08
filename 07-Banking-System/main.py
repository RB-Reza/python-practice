import bank as B

all_accounts={}

while True:
    
    try:
        print('\n----MENU----')
        print('1 => new account ')
        print('2 => View Account Details')
        print('3 => Deposit  ')
        print('4 => Withdraw ')
        print('5 => history ')
        print('6 => Exit')
        a=input('Select an option (1, 2, 3, 4, 5, or 6 )')
        
        if a=='1':
            name=input('what is your name :  ')
            name2=B.SavingsAccount(name,int(input('How much money:  ')))
            all_accounts[name]=name2
       
        elif a=='2':
            name=input('what is your name :  ')
            if name in all_accounts:
               print(all_accounts[name])
            else:
                print('No sccount exists with this name ') 
       
        elif a=='3':
            name=input('what is your name :  ')
            if name in all_accounts:
                increase=int(input('How much money :  '))
                all_accounts[name].deposit(increase)
                print('ok ')
            else:
                print('No sccount exists with this name ')
            
        elif a=='4':
            name=input('what is your name :  ')
            if name in all_accounts:
                decrease=int(input('How much money :  '))            
                all_accounts[name].withdraw(decrease)
                print('ok ')
            else:
                print('No sccount exists with this name ')
            
        elif a=='5':
            name=input('what is your name :  ')
            if name in all_accounts:
                if all_accounts[name].history!=[]:
                    print(all_accounts[name].history)
                else:
                    print(all_accounts[name])
       
        elif a=='6':
            print('good bya')
            break
        
        else:
            print('Invalid input. please enter a number (1, 2, 3, 4, 5, or 6 ). ')
   
    except ValueError: 
        print('Invalid input. please enter a number (1, 2, 3, 4, 5, or 6 ).')

  
