import csv

def main():
    path = "..\\state_visits.csv"  # setting variable to hold file pathway
    print("wilhug8130")
    # Open file
    with open(path, newline='') as csvfile:
        reader = csv.reader(csvfile) # Create reader variable

        next(reader) # Skip header row

        # Loop through each row
        for row in reader:
            print(row) # Print each row

main()
