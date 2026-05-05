# SBA Project - Module 1
with open('tasks.txt', 'r') as f:
    numbers = f.readlines()
total = sum(float(n.strip()) for n in numbers)
with open('report.txt', 'w') as f:
    f.write(f"Sonuc: {total * 1.2}")
print("Report created succesfully.")

# Module 2 Professional Review Branch
module_version = "2.0.1"
