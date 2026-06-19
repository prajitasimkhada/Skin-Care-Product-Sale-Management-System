def read_products():
    products = [] # To Initialize an empty list to store products
    current_id = 1 #  to Start with ID 1 for the first product
    
    try:
        file = open("product.txt", "r") #To Open the product file in read mode
        lines = file.readlines() # To Read all lines from the file
        file.close() # Close the file after reading
        
        for line in lines:
                parts = line.split(',') #It Split each line by commas
                if len(parts) >= 5: #To Check if the line has enough parts
                    name = parts[0]
                    brand = parts[1]
                    price = parts[2]
                    quantity = parts[3]
                    country = parts[4]
                    # To Check if price and quantity are valid float values 
                    if is_valid_float(price) and is_valid_float(quantity):
                        product = { # Create a product dictionary
                            'id': current_id,
                            'name': name,
                            'brand': brand,
                            'price': float(price),
                            'quantity': int(float(quantity)),
                            'country': country
                        }
                        products.append(product) #To Add the product to the list
                        current_id += 1 #To Increment the ID for the next product

#'''' Error handling if the product file is not found.
 #A message will be printed and the function will return an empty list.''''

    except Error:
        print("Product file not found. Starting with empty product list.")
    
    return products # Return the list of products

def is_valid_float(value):
    try:
        float(value) # Try to convert the value to float
        return True   # Return True if successful
    except ValueError:
        return False  # Return False if there is a ValueError

def create_product_dict(products):
    product_dict = {} # Initialize an empty dictionary
    for p in products:
        product_dict[p['id']] = p # Map product ID to product in the dictionary
    return product_dict # Return the product dictionary
