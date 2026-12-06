import security as sc

vault={}

while True:
    print('\n-----MENU -----')
    print('1 => Addnew agent')
    print('2 => View agent  ')
    print('3 => Exit        ')
    answer=input(' => Select an option:   <=')

    if answer=='1':
        name=input('please enter the agent name:  ')
        password=sc.generate__code()
        vault[name]=password
        print(f'Agent added successfully! password is => {password} ')

    elif answer=='2':
        name=input('please enter the agent name:   ')
        if name in vault:
            password=input('please enter password:  ')

            if sc.check__password(password):
                if password in vault[name] :
                    print(f'Access Granted. Agent => {name}, password => {vault[name]} ')
                else:
                    print('Access Denied. Incorrect password. ')
            else:
                print('Access Denied. password must be exactly 4 digits.')
        else:
            print('Access Denied. Agent not fund.')

    elif answer=='3':
        print('Good bye')
        break
    else:
        print('Invalid input.  Please enter 1, 2, or 3.') 


            

    
