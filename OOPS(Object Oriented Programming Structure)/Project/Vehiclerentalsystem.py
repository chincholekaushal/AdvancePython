#...................................................................................................

# Vehicle Rental System

#...................................................................................................

class Vehicle:
    def __init__(self,vid,vname,rent_per_day,stock):
        self.vid=vid
        self.vname=vname
        self.rent_per_day=rent_per_day
        self.stock=stock
        self.rented=0

    def __str__(self):
        return f"{self.vid:<10} {self.__class__.__name__:<10} {self.vname:<20} {self.rent_per_day:<15} {self.stock:<10} {self.rented:<10}"


class Car(Vehicle):
    def __init__(self,vid,vname,rent_per_day,stock):
        super().__init__(vid,vname,rent_per_day,stock)


class Bike(Vehicle):
    def __init__(self,vid,vname,rent_per_day,stock):
        super().__init__(vid,vname,rent_per_day,stock)


class VehicleRentalSystem:
    def __init__(self):
        self.db={}
        self.rentals={}   # {customer_name: [(vid, qty, days, total)]}

    def add_vehicle(self,vehicle):
        if vehicle.vid in self.db:
            print(" Vehicle ID already exists.")
        else:
            self.db[vehicle.vid]=vehicle
            print(" Vehicle added successfully!")

    def display(self):
        if not self.db:
            print("No vehicles available.")
        else:
            print("{:<10} {:<10} {:<20} {:<15} {:<10} {:<10}".format(
                "ID", "Type", "Name", "Rent/Day", "Stock", "Rented"))
            print("=" * 80)
            for v in self.db.values():
                print(v)

    def generate_receipt(self,customer,vehicle,qty,days,total):
        print("\n========== RENTAL RECEIPT ==========")
        print(f"Customer Name : {customer}")
        print(f"Vehicle ID    : {vehicle.vid}")
        print(f"Vehicle Type  : {vehicle.__class__.__name__}")
        print(f"Vehicle Name  : {vehicle.vname}")
        print(f"Rent per Day  : ₹{vehicle.rent_per_day}")
        print(f"Quantity      : {qty}")
        print(f"Days          : {days}")
        print(f"------------------------------")
        print(f"Total Rent    : ₹{total}")
        print("====================================\n")

    def rent_vehicle(self,customer,vid,qty,days):
        if vid in self.db:
            vehicle=self.db[vid]
            if qty <= vehicle.stock:
                vehicle.stock -= qty
                vehicle.rented += qty
                total = qty * days * vehicle.rent_per_day

                # Record rental for customer
                if customer not in self.rentals:
                    self.rentals[customer] = []
                self.rentals[customer].append((vid, qty, days, total))

                print(f" {customer} rented {qty} {vehicle.__class__.__name__}(s) "
                      f"for {days} days. Total Rent = ₹{total}")

                # Print receipt
                self.generate_receipt(customer,vehicle,qty,days,total)

            else:
                print(" Not enough stock available.")
        else:
            print(" Vehicle ID not found.")

    def return_vehicle(self,customer,vid,qty):
        if customer not in self.rentals:
            print(" This customer has no rentals.")
            return

        if vid not in self.db:
            print(" Vehicle ID not found.")
            return

        vehicle=self.db[vid]
        if qty <= vehicle.rented:
            vehicle.rented -= qty
            vehicle.stock += qty
            print(f" {customer} returned {qty} {vehicle.__class__.__name__}(s).")

            # Update customer's rentals
            updated_list=[]
            for record in self.rentals[customer]:
                rvid,rqty,days,total=record
                if rvid==vid and qty <= rqty:
                    rqty -= qty
                    if rqty > 0:  # keep remaining rentals
                        updated_list.append((rvid,rqty,days,rqty * days * vehicle.rent_per_day))
                else:
                    updated_list.append(record)
            self.rentals[customer] = updated_list
        else:
            print(" Return quantity cannot be more than rented vehicles.")

    def remove_vehicle(self,vid):
        if vid in self.db:
            del self.db[vid]
            print(" Vehicle removed successfully!")
        else:
            print(" Vehicle ID not found.")

    def manage_stock(self,vid,choice,qty):
        if vid in self.db:
            if choice==1:
                self.db[vid].stock += qty
                print(f"Stock updated! New stock: {self.db[vid].stock}")
            elif choice==2:
                if qty > self.db[vid].stock:
                    print("Error: Cannot delete more stock than available.")
                else:
                    self.db[vid].stock -= qty
                    print(f"Stock updated! New stock: {self.db[vid].stock}")
        else:
            print(" Vehicle ID not found.")

    def show_customer_rentals(self,customer):
        if customer in self.rentals and self.rentals[customer]:
            print(f"\n Rentals for {customer}:")
            print("{:<10} {:<10} {:<10} {:<10}".format("VID", "Qty", "Days", "Total"))
            print("=" * 40)
            for vid, qty, days, total in self.rentals[customer]:
                print(f"{vid:<10} {qty:<10} {days:<10} ₹{total:<10}")
        else:
            print(f"{customer} has no active rentals.")


system = VehicleRentalSystem()

while True:
    print("\n== Vehicle Rental System ==")
    print("1. Add Vehicle")
    print("2. Display Vehicles")
    print("3. Rent Vehicle")
    print("4. Return Vehicle")
    print("5. Remove Vehicle")
    print("6. Manage Stock")
    print("7. Show Customer Rentals")
    print("8. Exit")

    ch=int(input("Enter your choice: "))

    if ch==1:
        vid=int(input("Enter Vehicle ID: "))
        vtype=input("Enter Vehicle Type (Car/Bike): ")
        vname=input("Enter Vehicle Name: ")
        rent_per_day=int(input("Enter Rent per Day: "))
        stock=int(input("Enter Stock: "))

        if vtype.lower() == "car":
            vehicle=Car(vid,vname,rent_per_day,stock)
        elif vtype.lower() == "bike":
            vehicle=Bike(vid,vname,rent_per_day,stock)
        else:
            print("Invalid Vehicle Type.")
            continue

        system.add_vehicle(vehicle)

    elif ch==2:
        system.display()

    elif ch==3:
        customer=input("Enter Customer Name: ")
        vid=int(input("Enter Vehicle ID to rent: "))
        qty=int(input("Enter quantity to rent: "))
        days=int(input("Enter number of days: "))
        system.rent_vehicle(customer,vid,qty,days)

    elif ch==4:
        customer=input("Enter Customer Name: ")
        vid=int(input("Enter Vehicle ID to return: "))
        qty=int(input("Enter quantity to return: "))
        system.return_vehicle(customer, vid, qty)

    elif ch==5:
        vid=int(input("Enter Vehicle ID to remove: "))
        system.remove_vehicle(vid)

    elif ch==6:
        vid=int(input("Enter Vehicle ID to manage stock: "))
        print("1. Add Stock")
        print("2. Delete Stock")
        stock_choice=int(input("Enter your choice: "))
        qty=int(input("Enter quantity: "))
        system.manage_stock(vid, stock_choice, qty)

    elif ch==7:
        customer=input("Enter Customer Name: ")
        system.show_customer_rentals(customer)

    elif ch==8:
        print("Exiting Vehicle Rental System. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")

#...................................................................................................
