import pandas as pd
import matplotlib.pyplot as plt

def main():
    print("wilhug8130")

    # Store a roster of 10 students in an array
    students = [
        "Alice",
        "Brian",
        "Cathy",
        "David",
        "Emma",
        "Frank",
        "Grace",
        "Henry",
        "Isabel",
        "Jason"
        ]

    # Step 3a: Create arrays for the student names and the subjects to be
    # combined into a MultiIndex.
    student_names = []
    subjects = []

    # Loop through each student and assign both subjects to build the index lists
    for student in students:
        student_names.append(student)
        subjects.append("Math")
        student_names.append(student)
        subjects.append("Science")

    # Step 3b: Create the MultiIndex using the student and subject arrays
    multi_index = pd.MultiIndex.from_arrays(
        [student_names, subjects],
        names=["Student","Subject"])

    # Step 4a: Create a list of grades that matches the MultiIndex order
    grades = [88, 91, 76, 84, 93, 95, 85, 80, 90, 89,
              72, 78, 87, 92, 94, 90, 81, 85, 89, 88]

    # Step 4b: Create the DataFrame of grades for each student and subject
    df = pd.DataFrame({"Grade": grades}, index=multi_index)

    # Step 5: Display the DataFrame so all student grades can be seen
    print("\nClassroom Grades DataFrame:")
    print(df)

    # Step 6: Group the DataFrame by Subject and calculate the mean grade for each
    subject_means = df.groupby(level="Subject").mean()

    # Display the grouped mean values
    print("\nMean Grade by Subject:")
    print(subject_means)

    # Create a bar graph showing the average grade for each subject
    subject_means.plot(kind="bar", legend=True)

    # Add a title and axis labels to make the graph easy to read
    plt.title("Average Grade by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Average Grade")

    # Display the bar graph
    plt.show()

main()
