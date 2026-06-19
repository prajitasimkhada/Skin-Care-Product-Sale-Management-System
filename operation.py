import datetime
from read import read_products, create_product_dict
from write import write_products, write_invoice

# Function to display available products
def display_products(products):
    if not products:
        print("No products available.") # If no products are in the listthis message is printed
    else:
        print("\nAvailable Products:\n")
        print("+-----------------------------------------------------------------------------------------------------+")
        print("|                          We Care: Your Skin, Our Priority                                           |") 
        print("+-----+---------------------+---------------------+---------+------------+----------------------------+")
        print("| ID  | Product             | Brand               | Stock   | Price (Rs) | Country                    |")
        print("+-----+---------------------+---------------------+---------+------------+----------------------------+")
        for p in products:
            # Prepare product details for display
            id_str = str(p['id'])
            name_str = p['name']
            brand_str = p['brand']
            stock_str = str(p['quantity'])
            price_str = str(int(p['price']))
            country_str = p['country']
            # Format and print product details in tabular form
            print("| " + id_str + " " * (4 - len(id_str)) +
                  "| " + name_str + " " * (20 - len(name_str)) +
                  "| " + brand_str + " " * (20 - len(brand_str)) +
                  "|" + stock_str + " " * (6 - len(stock_str)) +
                  "   | " + price_str + " " * (10 - len(price_str)) +
                  " | " + country_str + " " * (27 - len(country_str)) + "|")
        print("+-----+---------------------+---------------------+---------+------------+----------------------------+")
# Function to handle purchasing of products
def purchase_products(products, product_dict):
    user_products = []
    brand_products = []
    quantity_products = []
    price_products = []
    total = 0
    total_free_items = 0

    while True:
        customer_buy = input("Enter the product ID (1 to 3): ")
        
        try:
            customer_buy = int(customer_buy)
        except ValueError:
            print("Invalid product ID. Please enter a valid number.")
            continue

        if customer_buy == 0: # Exit the loop if the user enters 0
            break

        if customer_buy in product_dict:
            quantity = input("Enter quantity to purchase: ")
            try:
                quantity = int(quantity)
            except ValueError:
                print("Invalid quantity. Please enter a valid number.")
                continue

            if quantity > 0:
                item = product_dict[customer_buy]
                stock = item['quantity']
                free = quantity // 3  # Calculate free items based on buy 3, get 1 free policy
                total_qty = quantity + free

                if total_qty <= stock: # Update stock
                    item['quantity'] = stock - total_qty
                    cost = quantity * item['price']
                    # Store purchased product details
                    user_products.append(item['name'])
                    brand_products.append(item['brand'])
                    quantity_products.append(quantity)
                    price_products.append(item['price'])

                    total += cost
                    total_free_items += free

                    print("Purchased: " + str(quantity) + ", Free: " + str(free) + 
                          ", Delivered: " + str(total_qty))
                    print("Remaining stock: " + str(item['quantity']))

                    cont = input("Do you want to buy more? (y/n): ")
                    if cont.lower() != "y":
                        break  # Exit the loop if user chooses not to buy more
                else:
                    print("Not enough stock.")
            else:
                print("Quantity must be more than 0.")
        else:
            print("Invalid product ID.")

    if user_products:
        generate_purchase_invoice(user_products, brand_products, quantity_products, 
                                price_products, total, total_free_items)
        write_products(products) # Save updated product data to file
    else:
        print("No purchases made.")
# Function to generate and print the purchase invoice
def generate_purchase_invoice(user_products, brand_products, quantity_products, 
                            price_products, total, total_free_items):
    name = input("Customer name: ")
    phone = input("Customer phone number: ")
    email = input("Customer email address: ")
    now = datetime.datetime.now()

    # Manual date and time 
    year = str(now.year)
    month = str(now.month)
    day = str(now.day)
    hour = str(now.hour)
    minute = str(now.minute)
    second = str(now.second)
# Create a unique filename for the invoice
    filename = "invoice_" + name.replace(" ", "_") + "_" + \
               year + (("0" + month) if now.month < 10 else month) + \
               (("0" + day) if now.day < 10 else day) + "_" + \
               (("0" + hour) if now.hour < 10 else hour) + \
               (("0" + minute) if now.minute < 10 else minute) + \
               (("0" + second) if now.second < 10 else second) + ".txt"
# Prepare lines to write to the invoice file
    lines_to_write = []
    lines_to_write.append("           We Care: Your Skin, Our Priority                  \n")
    lines_to_write.append("                        INVOICE BILL                        \n")
    lines_to_write.append("--------------------------------------------------------------------------\n")
    lines_to_write.append("Date: " + day + "-" + month + "-" + year + "\n")
    lines_to_write.append("Time: " + hour + ":" + minute + ":" + second + "\n")
    lines_to_write.append("--------------------------------------------------------------------------\n")
    lines_to_write.append("Customer Details:\n")
    lines_to_write.append("--------------------------------------------------------------------------\n")
    lines_to_write.append("Name:     " + name + "\n")
    lines_to_write.append("Phone:    " + phone + "\n")
    lines_to_write.append("Email:    " + email + "\n")
    lines_to_write.append("--------------------------------------------------------------------------\n")
    lines_to_write.append("Products Purchased:\n")
    lines_to_write.append("--------------------------------------------------------------------------\n")
    lines_to_write.append("| Product Name            | Brand        | Quantity |Price  | Total      |\n")
    lines_to_write.append("--------------------------------------------------------------------------\n")
# Add product details to the invoice
    for i in range(len(user_products)):
        pname = user_products[i]
        brand = brand_products[i]
        qty = quantity_products[i]
        price = int(price_products[i])
        total_item = qty * price
        line = "|" + pname + " " * (25 - len(pname)) + \
               "| " + brand + " " * (13 - len(brand)) + \
               "| " + str(qty) + " " * (9 - len(str(qty))) + \
               "| " + str(price) + " " * (6 - len(str(price))) + \
               "| " + str(total_item) + " " * (10 - len(str(total_item))) + "|\n"
        lines_to_write.append(line)
# Add discount details to the invoice
    discount = total_free_items * price_products[0] if price_products else 0
    lines_to_write.append("-----------------------------------------------------------\n")
    lines_to_write.append("Subtotal:                                          " + str(int(total + discount)) + "\n")
    lines_to_write.append("Discount (Buy 3 Get 1 Free):                      -" + str(int(discount)) + "\n")
    lines_to_write.append("Total:                                             " + str(int(total)) + "\n")
    lines_to_write.append("-----------------------------------------------------------\n")
    lines_to_write.append("         Thank you for shopping with us!                    \n")
# Write the invoice lines to the file
    write_invoice(lines_to_write, filename)

# Function to handle restocking of products
def restock_products(products, product_dict):
    display_products(products)
    restocked_items = []
    total_cost = 0
    supplier = input("Enter supplier name: ")

    while True:
        try:
            product_id = int(input("Enter the product ID to restock: "))
            if product_id in product_dict:
                quantity = int(input("Enter quantity to restock: "))
                if quantity > 0:
                    product = product_dict[product_id]
                    rate = product['price']
                    total_item_cost = rate * quantity
# Store restocked item details
                    restocked_items.append({
                        'name': product['name'],
                        'brand': product['brand'],
                        'quantity': quantity,
                        'rate': rate,
                        'total_cost': total_item_cost
                    })
                    # Update stock
                    product['quantity'] += quantity
                    total_cost += total_item_cost

                    cont = input("Do you want to restock more products? (y/n): ")
                    if cont.lower() != 'y':
                        break # Exit loop if user chooses not to restock more
                else:
                    print("Quantity must be more than 0.")
            else:
                print("Invalid product ID.")
        except ValueError:
            print("Invalid input. Please enter valid numbers.")

    if restocked_items: # save updated product data to file
        generate_restock_invoice(restocked_items, total_cost, supplier)
        write_products(products)
    else:
        print("No products were restocked.")
# Function to generate and print the restock invoice
def generate_restock_invoice(restocked_items, total_cost, supplier):
    now = datetime.datetime.now()

    year = str(now.year)
    month = str(now.month)
    day = str(now.day)
    hour = str(now.hour)
    minute = str(now.minute)
    second = str(now.second)

    date_str = day + "-" + month + "-" + year
    time_str = hour + ":" + minute + ":" + second

    filename = "restock_" + supplier.replace(" ", "_") + "_" + \
               year + (("0" + month) if now.month < 10 else month) + \
               (("0" + day) if now.day < 10 else day) + "_" + \
               (("0" + hour) if now.hour < 10 else hour) + \
               (("0" + minute) if now.minute < 10 else minute) + \
               (("0" + second) if now.second < 10 else second) + ".txt"

    lines_to_write = []
    lines_to_write.append("           We Care: Your Skin, Our Priority                \n")
    lines_to_write.append("                        RESTOCK INVOICE                    \n")
    lines_to_write.append("-----------------------------------------------------------\n")
    lines_to_write.append("Supplier: " + supplier + "\n")
    lines_to_write.append("Date: " + date_str + "      Time: " + time_str + "\n")
    lines_to_write.append("-----------------------------------------------------------\n")
    lines_to_write.append("| Product Name       | Brand       | Qty  | Rate  | Total     |\n")
    lines_to_write.append("-----------------------------------------------------------\n")

    for item in restocked_items:
        line = "| " + item['name'] + " " * (20 - len(item['name'])) + \
               "| " + item['brand'] + " " * (13 - len(item['brand'])) + \
               "| " + str(item['quantity']) + " " * (5 - len(str(item['quantity']))) + \
               "| " + str(int(item['rate'])) + " " * (6 - len(str(int(item['rate'])))) + \
               "| " + str(int(item['total_cost'])) + " " * (9 - len(str(int(item['total_cost'])))) + "|\n"
        lines_to_write.append(line)

    lines_to_write.append("-----------------------------------------------------------\n")
    lines_to_write.append("Total Cost:                                  " + str(int(total_cost)) + "\n")
    lines_to_write.append("-----------------------------------------------------------\n")
    lines_to_write.append("       Thank you for updating the stock!                    \n")

    write_invoice(lines_to_write, filename)
