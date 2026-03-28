import csv
import matplotlib.pyplot as plt

def main():
    path = "..\\state_visits.csv"

    states=[] # List to store state names
    visits=[] # List to store number of visits

    # Open CSV file
    with open(path, newline='') as csvfile:
        reader = csv.reader(csvfile) # Create reader variable

        next(reader) #skip header row

        # Lopp through each row in the file
        for row in reader:
            states.append(row[0]) # Add state name to list
            visits.append(int(row[1])) # Convert visits to integer

    # Create bar graph
    plt.bar(states, visits, color='g', label="States Visited")

    # Label x-axis
    plt.xlabel("States Visited")

    # Label y-axis
    plt.ylabel("Number of Visits")

    # Add chart title
    plt.title("wilhug8130 States I Have Visited")

    # Add Legend to graph
    plt.legend()

    # Display graph
    plt.show()

main()
