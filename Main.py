Table_information = {
    "table 1": { 
9 :  False, 
10 :  False, 
    }
}

def Main_menu():
    print("main menu")
    print('table reservation')
    print('order food')
    print('sign in')

    while True:
        next_page = input('next page')
        
        if next_page == '1':
            Table_res() 
            break 
        if next_page == '2':
            Order_food()
            break
        if next_page == '3':
            Sign_in() 
            break
        else:
            print ('invalid selection')

def Table_res():
    print('table res menu')
    

    table_selection = input('which table would you like?'):

def Order_food():
    print('order food menu')

def Sign_in():
    print('sign in menu')

Main_menu()
