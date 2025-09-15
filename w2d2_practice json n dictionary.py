# Save a dictionary (e.g., book info: title, author, year) to JSON, then reload it.
import json
book_info = {
    "title": "To welcome a Mockingbird",
    "author": "Lee Harper",
    "year": 1999            # how can I store multiple sets in one dictionary?
}

with open("book_info.json", "w") as f:
    json.dump(book_info, f)

with open("book_info.json", "r") as f:
    bookinfo = json.load(f)

print(bookinfo)