
from functions import *

if __name__ == "__main__":

    restaurant_menu_list = [
  {
    "name": "burrito",
    "calories": 500,
    "price": 12.90,
    "is_vegetarian": "yes",
    "spicy_level": 2
  },
  {
    "name": "rice bowl",
    "calories": 400,
    "price": 14.90,
    "is_vegetarian": "no",
    "spicy_level": 3
  },
  {
    "name": "margherita",
    "calories": 800,
    "price": 18.90,
    "is_vegetarian": "no",
    "spicy_level": 2
  }
] # the list of menu items（stored as list of dictionaries）
     
    the_menu = { "L" : "List",
                 "A" : "Add",
                 "U" : "Update",
                 "D" : "Delete",
                 "M" : "Show average price",
                 "S" : "Save the data to file",
                 "R" : "Restore data from file",
                 "Q" : "Quit this program"} # TODO 1: add the options from the instructions
    list_menu = {
        "A": "complete menu",
        "V": "vegetarian dishes only",
    }# list_menu will contain the “List” menu sub-options

    spicy_scale_map = {
        1: "Not spicy",
        2: "Low key spicy",
        3: "Hot",
        4: "Diabolical",
    } # spicy_scale_map will
    
    opt = None

    while True:
        print_main_menu(the_menu) # TODO 1: uncomment, define the function, and call with the menu as an argument
        print("::: Enter an option")
        opt = input("> ")

        if opt == 'q' or opt == 'Q': # TODO 2: make Q or q quit the program
            print("Goodbye!\n")
            break # exit the main `while` loop
        elif opt == 'L':
            list_helper(list_menu, restaurant_menu_list, spicy_scale_map)
        elif opt == 'A':
            add_helper(restaurant_menu_list, spicy_scale_map)      
        elif opt == 'D':
            restaurant_menu_list = delete_helper(restaurant_menu_list, spicy_scale_map)
        elif opt == 'S':
            save_helper(restaurant_menu_list)   
        elif opt == 'R':
            load_helper(restaurant_menu_list, spicy_scale_map)
        elif opt == 'U':
            update_helper(restaurant_menu_list, spicy_scale_map)

        else:
            if opt in the_menu: # TODO 3: check of the character stored in opt is in the_menu dictionary
                print(f"You selected option {opt} to > {the_menu[opt]}.")
            else:
                print(f"WARNING: {opt} is an invalid option.\n")

    print("Have a delicious day!")
