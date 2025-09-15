count = 0
while count < 5:
    print("Count is", count)
    count += 1


print("---")    

for i in range(10):
    # Skip numbers divisible by 3
    if i % 3 == 0:
        continue
    # Stop the loop when i equals 9
    if i == 9:
        break
    print(i)

