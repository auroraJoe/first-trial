import json # for JSON files

product = {
    "id": 1234,
    "name": "egg",
    "price": "0.40",
    "in_stock": True
}
# save to file
with open("product.json", "w") as f:
    json.dump(product, f)

# load from file
with open("product.json", "r") as f:
    product_loaded = json.load(f)

print(product_loaded)
print(product_loaded["name"])

