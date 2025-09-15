import csv # already in the standard library

with open("data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["ID", "Name/Organization", "Address1", "Address2", "City"])  # write header row
    writer.writerow([3499, "Charly Becool", "Elm Street 30", "8q3049 Querbeet", "New Haven"])
    writer.writerow([3500, "Dora Farmhouse", "Hauptstrasse 5", "23092 Unter den Linden", "Berlin-Weideland"])

with open("data.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

