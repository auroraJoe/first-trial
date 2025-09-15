with open("notes.txt", "w") as f:
    f.write("Sers, das ist der ersten Anfang von allen Files!!\n")
    f.write("Python geht mir am Sender!")

with open("notes.txt", "r") as f:
    content = f.read()

print(content)
