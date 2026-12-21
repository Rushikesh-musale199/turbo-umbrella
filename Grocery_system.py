
from collections import deque
import time

# =================================
# 1. HASH MAP AND SET
# =================================

products = {}       # Hash Map
product_codes = set()  # Set

# =================================
# 2. QUEUE
# =================================

orders = deque()

# =================================
# 3. STACK
# =================================

history = []
current_product = None

# =================================
# 4. LINKED LIST
# =================================

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def add(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head

            while temp.next is not None:
                temp = temp.next

            temp.next = new_node

    def display(self):
        temp = self.head

        if temp is None:
            print("No products in linked list.")
            return

        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


product_list = LinkedList()

# =================================
# 5. TREE
# =================================

category_tree = {
    "Grocery": {
        "Food": ["Rice", "Sugar", "Wheat"],
        "Drinks": ["Milk", "Juice", "Water"],
        "Household": ["Soap", "Detergent"]
    }
}


def display_tree(tree, level=0):
    for key, value in tree.items():
        print("  " * level + "|-- " + key)

        if isinstance(value, dict):
            display_tree(value, level + 1)

        elif isinstance(value, list):
            for item in value:
                print("  " * (level + 1) + "|-- " + item)


# =================================
# 6. ADD PRODUCT
# =================================

def add_product():

    code = input("Enter product code: ").upper()

    if code in product_codes:
        print("Error: Duplicate product code!")
        return

    name = input("Enter product name: ")

    try:
        quantity = int(input("Enter quantity: "))

        if quantity < 0:
            print("Quantity cannot be negative.")
            return

    except ValueError:
        print("Enter a valid quantity.")
        return

    products[code] = {
        "name": name,
        "quantity": quantity
    }

    product_codes.add(code)
    product_list.add(name)

    print("Product added successfully!")


# =================================
# 7. SEARCH PRODUCT
# =================================

def search_product():

    global current_product

    code = input("Enter product code: ").upper()

    if code in products:

        if current_product is not None:
            history.append(current_product)

        current_product = code

        print("\nProduct Found!")
        print("Code:", code)
        print("Name:", products[code]["name"])
        print("Quantity:", products[code]["quantity"])

    else:
        print("Product not found.")


# =================================
# 8. GO BACK TO PREVIOUS PRODUCT
# =================================

def go_back():

    global current_product

    if history:
        current_product = history.pop()

        print("Previous Product:")
        print("Code:", current_product)
        print("Name:", products[current_product]["name"])

    else:
        print("No previous browsing history.")


# =================================
# 9. ADD CUSTOMER ORDER
# =================================

def add_order():

    code = input("Enter product code: ").upper()

    if code not in products:
        print("Product not found.")
        return

    try:
        quantity = int(input("Enter order quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

    except ValueError:
        print("Enter a valid quantity.")
        return

    order = {
        "product_code": code,
        "quantity": quantity
    }

    orders.append(order)

    print("Order added to queue successfully!")


# =================================
# 10. PROCESS CUSTOMER ORDER
# =================================

def process_order():

    if not orders:
        print("No pending orders.")
        return

    order = orders[0]

    code = order["product_code"]
    quantity = order["quantity"]

    if products[code]["quantity"] < quantity:
        print("Insufficient stock. Order remains pending.")
        return

    orders.popleft()

    products[code]["quantity"] -= quantity

    print("Order processed successfully!")
    print("Product:", products[code]["name"])
    print("Quantity:", quantity)
    print("Remaining stock:", products[code]["quantity"])


# =================================
# 11. DISPLAY ALL PRODUCTS
# =================================

def display_products():

    if not products:
        print("No products available.")
        return

    print("\n--- PRODUCT STOCK ---")

    for code, details in products.items():

        print(
            code,
            "|",
            details["name"],
            "| Quantity:",
            details["quantity"]
        )


# =================================
# 12. DISPLAY LINKED LIST
# =================================

def show_linked_list():

    print("\nProduct Linked List:")

    product_list.display()


# =================================
# 13. DISPLAY CATEGORY TREE
# =================================

def show_categories():

    print("\nProduct Category Tree:")

    display_tree(category_tree)


# =================================
# 14. TEST WITH 10,000 RECORDS
# =================================

def performance_test():

    test_products = {}

    for i in range(10000):
        code = "P" + str(i)

        test_products[code] = {
            "name": "Product" + str(i),
            "quantity": 50
        }

    search_code = "P9999"

    start = time.perf_counter()

    result = test_products.get(search_code)

    end = time.perf_counter()

    print("\n10,000 Record Performance Test")

    print("Search result:", result)

    print("Lookup time:", end - start, "seconds")


# =================================
# 15. MAIN MENU
# =================================

while True:

    print("\n================================")
    print("   GROCERY SHOP MANAGEMENT")
    print("================================")

    print("1. Add Product")
    print("2. Search Product")
    print("3. Display All Products")
    print("4. Add Customer Order")
    print("5. Process Customer Order")
    print("6. Go Back to Previous Product")
    print("7. Display Linked List")
    print("8. Display Category Tree")
    print("9. Performance Test (10,000 Records)")
    print("10. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        search_product()

    elif choice == "3":
        display_products()

    elif choice == "4":
        add_order()

    elif choice == "5":
        process_order()

    elif choice == "6":
        go_back()

    elif choice == "7":
        show_linked_list()

    elif choice == "8":
        show_categories()

    elif choice == "9":
        performance_test()

    elif choice == "10":
        print("Thank you for using Grocery Shop System!")
        break

    else:
        print("Invalid choice. Please try again.")
