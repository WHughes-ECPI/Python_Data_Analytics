import pandas as pd
import matplotlib.pyplot as plt

def main():
    studentID = "wilhug8130"

    # Print Student Id
    print("Student ID:", studentID)
    print()

    # Create data for ballroom capacities
    data = {"Names": ["Ballroom 1", "Ballroom 2", "Ballroom 3"],
            "Capacity": [25000, 11000, 5000]
           }

    df = pd.DataFrame(data)

    # Print table showing ballroom capacities
    print(df)
    print()

    # Bar Graph
    plt.figure()
    plt.bar(df["Names"], df["Capacity"], label="Capacity")
    plt.title("Ballroom Capcity")
    plt.xlabel("Ballrooms")
    plt.ylabel("Capacity")
    plt.legend()
    plt.show()

    # Pie Chart
    demographics = ["Children", "Adults", "Teens"]
    values = [18000, 13000, 10000]

    plt.figure()
    plt.pie(values, labels=demographics)
    plt.title("Attendees")
    plt.ylabel("Attendees")
    plt.legend(demographics)
    plt.show()


# Run program
main()
