def write_products(products):
    file = open("product.txt", "w") # Open the product file in write mode
    for p in products: # Write product details separating each field with a comma
        file.write(p['name'] + "," + p['brand'] + "," + str(p['price']) + "," + 
                  str(p['quantity']) + "," + p['country'] + "\n")
    file.close() # Close the file after writing


def write_invoice(lines_to_write, filename):
    file = open(filename, "w") # Open the invoice file in write mode
    file.writelines(lines_to_write) # Write the provided lines to the file
    file.close() # Close the file after writing
    
    file = open(filename, "r") # Reopen the file in read mode to display the contents
    print(file.read()) # Print the contents of the file to the shell
    file.close() # Close the file after reading
