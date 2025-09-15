# Bonus 🎯 JSON-style: 
#   Create a dictionary that represents a product in an online store (with 
#       keys like "name", "price", "in_stock").
#   Print a sentence like: "The product Laptop costs 999.99 and is in stock: True."

jsondict = {
    "name": "Laptop",
    "price": "10390394",
    "in_stock": True
}

print(f"The product {jsondict['name']} costs {jsondict['price']} and is on stock: {jsondict['in_stock']}.")

# 🔑 Key Takeaway: JSON from the real world → use json.load() 
# → becomes a Python dictionary. That’s why I said the bonus exercise is 
# “JSON-style”: it’s training you to think in terms of key–value data, 
# which you’ll soon read from real files and APIs.