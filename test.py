
# checks if `val` is a string
assert is_num("6.7") == True
assert is_num("12r9") == False
assert is_num(8) == False
assert is_num("8.1.1") == False
assert is_num("8.apple") == False
# checks if contain between 3 and 25 characters
assert is_valid_name("a") == False
assert is_valid_name("bo") == False
assert is_valid_name(42) == False
assert is_valid_name(["soup"]) == False
assert is_valid_name("soup") == True
# checks if spicy_level_str is a text containing an integer value that maps to a key in the priority_map
assert is_valid_spicy_level("3", spicy_scale_map) == True
assert is_valid_spicy_level(1, spicy_scale_map) == False
assert is_valid_spicy_level("3a", spicy_scale_map) == False
assert is_valid_spicy_level("6", spicy_scale_map) == False
# checks if a text is 'yes' or 'no'
assert is_valid_is_vegetarian("yes") == True
assert is_valid_is_vegetarian("no") == True
assert is_valid_is_vegetarian("YES") == False
assert is_valid_is_vegetarian(1) == False
# checks if a text containing decimal number
assert is_valid_price("12.85") == True
assert is_valid_price("12,85") == False
assert is_valid_price("1.99") == True
assert is_valid_price(1.99) == False
assert is_valid_price("abc") == False
# checks if a text containing integer value
assert is_valid_calories("200") == True
assert is_valid_calories(200) == False
assert is_valid_calories("1200") == True
assert is_valid_calories("2.8") == False
assert is_valid_calories("hundred") == False





assert delete_dish([], '0') == 0 # if the input list is empty
assert delete_dish(['burrito', 'margherita', 'salad'], 1) == None #if idx is not of type string
assert delete_dish(['burrito', 'margherita', 'salad'], '-1') == -1 #is_valid_index() == False
assert delete_dish(['burrito', 'margherita', 'salad'], 'a') == -1 
assert delete_dish(['burrito', 'margherita', 'salad'], '1') == 'margherita'

# checks if idx is a numeric index >= start_idx
assert is_valid_index("1", [1, 2, 3, 4, 5], start_idx=0) == True
assert is_valid_index("0", [1, 2, 3, 4, 5], start_idx=0) == True #index == start_idx returns True
assert is_valid_index("0", [], start_idx=0) == False 
assert is_valid_index("5", [1, 2, 3, 4, 5], start_idx=0) == False # it exceeds the size of in_list
assert is_valid_index("a", [1, 2, 3, 4, 5], start_idx=0) == False
assert is_valid_index("2", [1, 2, 3, 4, 5], start_idx=3) == False

#save_menu_to_csv
assert save_menu_to_csv([], 'savemenu.txt') == -1 # the last 4 characters in `filename` are not '.csv'
assert save_menu_to_csv([], 'savemenu.csv') == None # successfully write into `filename`
assert save_menu_to_csv([], 'savewritemenu.csv') == None 

#load_menu_from_csv
assert load_menu_from_csv('loadmenu.txt', [], spicy_scale_map) == -1 
assert load_menu_from_csv(' ', [], spicy_scale_map) == None # if `filename` does not exist
assert load_menu_from_csv('gfhf2235.the', [], spicy_scale_map) == -1

#get_new_menu_dish

dish_list_a = ["burrito", "500", "12.99", "yes", "1"]
assert get_new_menu_dish(dish_list_a, spicy_scale_map) == {
        "name": "burrito",
        "calories": 500,
        "price": 12.99,
        "is_vegetarian": "yes",
        "spicy_level": 1
    } # All fields are valid
dish_list_b = ["", "300", "5.99", "no", "2"]
assert get_new_menu_dish(dish_list_b, spicy_scale_map) == ("name", "") # Invalid name

dish_list_c = ["burrito", "abc", "5.99", "no", "2"]
assert get_new_menu_dish(dish_list_c, spicy_scale_map) == ("calories", "abc") # Invalid calories

dish_list_d = ["burrito", "400", "2abc", "yes", "3"]
assert get_new_menu_dish(dish_list_d, spicy_scale_map) == ("price", "2abc") # Invalid price

dish_list_e = ["burrito", "400", "9.99", "idk", "1"]
assert get_new_menu_dish(dish_list_e, spicy_scale_map) == ("is_vegetarian", "idk") # Invalid is_vegetarian

dish_list_f = ["Burrito", "500", "12.90", "yes", "7"]
assert get_new_menu_dish(dish_list_f, spicy_scale_map) == ("spicy_level", "7")  # Invalid spicy_level

#update_menu_dish
assert update_menu_dish(restaurant_menu_list, idx, spicy_scale_map, field_key, field_info, start_idx=0) == {'name':'burrito', 'calories': 500, 'price': 9.05, 'is_vegetarian': False, 'sp}
