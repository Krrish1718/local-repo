# Movie theater seating arrangement

rows = 5
cols = 6

# Create seating (0 = available, 1 = reserved)
seats = [[0 for j in range(cols)] for i in range(rows)]

# Pre-reserve some seats
seats[0][1] = 1
seats[2][3] = 1
seats[4][5] = 1

# Display seating
print("Seating Arrangement (0 = Available, X = Reserved):")
for i in range(rows):
    for j in range(cols):
        if seats[i][j] == 1:
            print(" X ", end="")
        else:
            print(" 0 ", end="")
    print()

# User chooses a seat
r = int(input("\nEnter row number (1 to 5): ")) - 1
c = int(input("Enter column number (1 to 6): ")) - 1

# Reserve seat
if seats[r][c] == 0:
    seats[r][c] = 1
    print("Seat successfully reserved!")
else:
    print("Seat already reserved!")

# Display updated seating
print("\nUpdated Seating Arrangement:")
for i in range(rows):
    for j in range(cols):
        if seats[i][j] == 1:
            print(" X ", end="")
        else:
            print(" 0 ", end="")
    print()