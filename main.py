from read import read_products, create_product_dict
from operation import display_products, purchase_products, restock_products


#'''This function displays a menu to the user,
#allowing them to view, sell, or restock products.'''


def main_menu():
    products = read_products()
    product_dict = create_product_dict(products) # Read product data from file
    
    while True:
        print("\n------------ MAIN MENU ------------")
        print("1. Display Products")
        print("2. Selling Products")
        print("3. Restock Products")
        print("4. Exit")
        choice = input("Enter your choice: ")
        
        if choice == '1':
            display_products(products)
        elif choice == '2':
            display_products(products)
            purchase_products(products, product_dict)
        elif choice == '3':
            restock_products(products, product_dict)
        elif choice == '4':
            print("Thank you for using our system. Goodbye!")
            break
        else:
            print("Invalid input. Please select 1, 2, 3, or 4.")


main_menu() #runs the main_menu 
