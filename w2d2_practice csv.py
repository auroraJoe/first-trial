# Create a CSV file with at least 3 rows of data (e.g., students + grades). Then read it back and print each row.
import csv
# Writing to a CSV file
with open('students_grades.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['Name', 'Grade'])
    writer.writerow(['Alice', 'A'])
    writer.writerow(['Bob', 'B'])

with open('students_grades.csv', 'r') as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)


        