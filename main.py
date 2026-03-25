class Coffee:
    # intiliaze coffee with name and price
    def __init__(self,name,price):
        self.name=name

        self.price=price

class Order:
    #intiliaze order with empty list
    def __init__(self):
        self.items=[]
        #add coffee to order
    def add_item(self,coffee):
        self.items.append(coffee)
        print(f"Added{coffee.name}to your order.")
        #calculate total price
    def total(self):
        return sum(item.price for item in self.items)
    #show order summary
    def show_order(self):
        if not self.items:
            print("No items in order.")
            return
        print("\nYour order:")
        for i, item in enumerate(self.items,1):
            print(f"{i}.{item.name}-${item.price}")
        print(f"Total: ${self.total()}\n")  
    #handle checkout process
    def checkout(self):
        if not self.items:
            print("your cart is empty.")
            return
        self.show_order()
        confirm=input("proceed to checkout? (yes/No):").strip().lower()
        if confirm =='Yes':
            print("Order confirmed! Thankyou")
            self.items.clear()
        else:
            print("checkout cancelled")
     # display menu and handle user input
def main():
    menu=[
        Coffee("Espresso",2.5),
        Coffee("lattee",3.5),
        Coffee("cappuccino",3.0),
        Coffee("Americano",2.0),
            
        ]  
    order=Order()
        #user interaction
    while True:
        print("\n--- Coffee menu ---") 
        for i, coffee in enumerate(menu,1):
            print(f"{i}.{coffee.name}-${coffee.price}")
        print("5.view Order")  
        print("6.checkout") 
        print("7.Exit")
        choice=input('choose an option: ') 
        if choice in ['1','2','3','4']:
            order.add_item(menu[int(choice)-1])
        elif choice=='5':
            order.show_order()
        elif choice=='6':
            order.checkout()   
        elif choice=='7':
            print("Thanks for visiting Goodbye!")
            break
        else:
            print("Invalid choice Try again later")
if __name__==main():

    main()




