def sell_product(inventory, product, quantity):
    if inventory[product]["stock"] < quantity:
        return "Insufficient stock"
    inventory[product]["stock"] -= quantity
    return "Sale successful"

def total_inventory_value(inventory):
    return sum(item["price"] * item["stock"] for item in inventory.values())

def low_stock_items(inventory):
    return [item for item, data in inventory.items() if data["stock"] < 10]

if __name__ == "__main__":
    # Sample inventory data
    inventory = {
        "apple": {"price": 2.5, "stock": 50},
        "banana": {"price": 1.0, "stock": 30},
        "orange": {"price": 3.0, "stock": 5},
        "grape": {"price": 4.0, "stock": 15}
    }
    
    print("Initial Inventory:")
    for item, data in inventory.items():
        print(f"{item}: Price = ${data['price']}, Stock = {data['stock']}")
    
    print(f"\nTotal Inventory Value: ${total_inventory_value(inventory)}")
    
    print(f"\nLow Stock Items (less than 10): {low_stock_items(inventory)}")
    
    # Simulate a sale
    result = sell_product(inventory, "orange", 3)
    print(f"\nSale of 3 oranges: {result}")
    print(f"Orange stock after sale: {inventory['orange']['stock']}")
    
    # Try to sell more than available
    result = sell_product(inventory, "orange", 10)
    print(f"Sale of 10 oranges: {result}")
