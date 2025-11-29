#..........................................................................................................

# Inventory Management System
# Features: Add, Display, Update, Search, Remove Products and Manage Stock

#............................................................................................................

class Inventory:
    db={}
    def __init__(self,id,product,price,stock):
        self.id=id
        self.product=product
        self.price=price
        self.stock=stock
        
    def add(self,paid,pname,pprice,pstock):
        Inventory.db[paid]={'product':pname,'price':pprice,'stock':pstock}

product=Inventory(1,'laptop',45000,5) 

while True:
    print("==Inventory Management System==")
    print("1. Add Product")
    print("2. Display Product")
    print("3. Update Product")
    print("4. Search Product")   
    print("5. Remove Product")
    print("6. Add / Delete Stock")  
    print("7. Exit")

    ch=int(input("Enter your choice: "))  

    if ch==1:
        paid=int(input("Enter product id: "))
        if paid in Inventory.db:
            print("Product ID already exists. Please use a different ID.")
            continue
        pname=input("Enter product name: ")
        pprice=int(input("Enter product price: "))
        pstock=int(input("Enter product stock: "))
        if pstock<0:
            print(" Please enter a valid stock quantity....")
            continue
        product.add(paid,pname,pprice,pstock)
        print("Product added successfully!") 

    elif ch==2:
        if not Inventory.db:
            print("No products available in the inventory.")
        else:
            print("{:<20} {:<20} {:<20} {:<20}".format('ID','Product Name','Product Price','Stock'))
            print("="*80)
            for pid, details in Inventory.db.items():
                print("{:<20} {:<20} {:<20} {:<20}".format(pid, details['product'], details['price'], details['stock']))

    elif ch==3:
        paid=int(input("Enter product id to update: "))
        if paid in Inventory.db:
            print("What do you want to update?")
            print("1. Product Name")
            print("2. Product Price")
            print("3. Product Stock")
            upadte_choice=int(input("Enter your choice: "))
            if upadte_choice==1:
                pname=input("Enter new product name: ")
                Inventory.db[paid]['product']=pname
                print("Product name updated successfully!")

            elif upadte_choice==2:
                pprice=int(input("Enter new product price: "))
                Inventory.db[paid]['price']=pprice
                print("Product price updated successfully!")

            elif upadte_choice==3:
                pstock=int(input("Enter new product stock: "))
                Inventory.db[paid]['stock']=pstock
                print("Product stock updated successfully!")
            else:
                print("Invalid choice. Please try again.")
        else:
            print("Product ID not found in inventory.")   

    elif ch==4:
        paid=int(input("Enter product id to search: "))
        if paid in Inventory.db:
            print("{:<20} {:<20} {:<20} {:<20}".format('ID','Product Name','Product Price','Stock'))
            print("="*80)
            details=Inventory.db[paid]
            print("{:<20} {:<20} {:<20} {:<20}".format(paid, details['product'], details['price'], details['stock']))
        else:
            print("Product ID not found in inventory.")

    elif ch==5:
        paid=int(input("Enter product id to remove: "))
        if paid in Inventory.db:
            del Inventory.db[paid]
            print("Product removed successfully!")
        else:
            print("Product ID not found in inventory.") 

    elif ch==6:
        paid=int(input("Enter product id to add/delete stock: "))
        if paid in Inventory.db:
            print("1. Add Stock")
            print("2. Delete Stock")
            ch=int(input("Enter your choice: "))

            if ch==1:
                add_qun=int(input("Enter stock quantity to add: "))
                Inventory.db[paid]['stock']+=add_qun
                print(f"Stock added successfully! New stock: {Inventory.db[paid]['stock']}")

            elif ch==2:
                del_qun=int(input("Enter stock quantity to delete: "))
                if del_qun > Inventory.db[paid]['stock']:
                    print("Error: Cannot delete more stock than available.")
                else:
                    Inventory.db[paid]['stock']-=del_qun
                    print(f"Stock deleted successfully! New stock: {Inventory.db[paid]['stock']}")
            else:
                print("Invalid choice. Please try again.")
        else:
            print("Product ID not found in inventory.")

    elif ch==7:
        print("Exiting Inventory Management System. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")

#............................................................................................................                        
