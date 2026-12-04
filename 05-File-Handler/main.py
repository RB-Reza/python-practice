 
while True:

    choice = input('1 => enter somthing, 2 => view, 3 => Eixt ')

    if choice == '1':

        new_text =input(' please enter somthing:  '   )
        with open('file.txt','a') as file:
            file.write(new_text+'\n')
            print("Saved successfully!")

    elif choice=='2':

        try:
            with open('file.txt','r') as file:
                counter=1
                for line in file:
                    counter+=1
                    print(f'{counter} => {line.strip()}')
        except FileNotFoundError:
            print("NO records found yet. Add something first!")
    elif choice=='3':

        print("good bye!")
        break
    else:
        
        print("please enter a valid number (1, 2, or 3).")

 
