
class Product:
    def __init__(self, name, product_id, price, quantity):
        self.name = name
        self.product_id = product_id
        self.price = price
        self.quantity = quantity

    def display(self):
        print("Product Name:", self.name)
        print("Product ID:", self.product_id)
        print("Price:", self.price)
        print("Quantity:", self.quantity)


class ProductMgmtSystem:
    def __init__(self):
        self.product_list = []

    # Insert Product
    def insert_product(self, name, product_id, price, quantity):
        product = Product(name, product_id, price, quantity)
        self.product_list.append(product)
        print("Product inserted successfully!")

    # Display Products
    def display_product(self):
        if len(self.product_list) == 0:
            print("No products found!")
        else:
            for product in self.product_list:
                product.display()
                print("---")

    # Delete Product
    def delete_product(self, product_id):
        for product in self.product_list:
            if product.product_id == product_id:
                self.product_list.remove(product)
                print("Product deleted successfully!")
                return

        print("Product not found!")


def main():
    system = ProductMgmtSystem()

    while True:
        print("\n===== Product Management System =====")
        print("1. Insert Product")
        print("2. Display Products")
        print("3. Delete Product")
        print("4. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            name = input("Enter Product Name: ")
            product_id = int(input("Enter Product ID: "))
            price = float(input("Enter Product Price: "))
            quantity = int(input("Enter Product Quantity: "))

            system.insert_product(name, product_id, price, quantity)

        elif choice == 2:
            system.display_product()

        elif choice == 3:
            product_id = int(input("Enter Product ID to delete: "))
            system.delete_product(product_id)

        elif choice == 4:
            print("Thank you! Exiting...")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()

