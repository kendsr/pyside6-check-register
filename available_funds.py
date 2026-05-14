import sqlite3

# DB = sqlite3.connect("/Users/kendsr/Library/CloudStorage/GoogleDrive-kendulinsr@gmail.com/My Drive/Finance.sqlite")
DB = sqlite3.connect("/Users/kendsr/Desktop/Production/Checking/Finance.sqlite")
C = DB.cursor()

C.execute('''
    select round(available,2) from available_funds
    ''')

print("Available Funds")
print("---------------")

for row in C:
    print(row[0])


C.close()
DB.close()
