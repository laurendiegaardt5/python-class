# Initialize an empty dictionary to store student data
students = {}

# Infinite loop to keep adding students until the user decides to stop
while True:
    # Get student's name and marks
    name = input("\nStudent name: ")
    m1 = float(input("Mark 1: "))
    m2 = float(input("Mark 2: "))
    m3 = float(input("Mark 3: "))

    # Calculate the average mark
    avg = (m1 + m2 + m3) / 3

    # Determine grade based on average
    if avg >= 90:
        grade = "A+"
    elif avg >= 80:
        grade = "A"
    elif avg >= 70:
        grade = "B"
    elif avg >= 60:
        grade = "C"
    elif avg >= 50:
        grade = "D"   # Fixed syntax error: added line break and comment here
    else:
        grade = "F"

    # Store marks, average, and grade in the dictionary
    students[name] = [m1, m2, m3, avg, grade]

    # Display the student's average and grade
    print(f"{name} → Average: {avg:.2f}, Grade: {grade}")

    # Ask the user whether to add another student
    if input("Add another student? (y/n): ").lower() != 'y':
        break  # Exit loop if user doesn't want to add more students

# Display summary of all students
print("\n--- Student Summary ---")
for n, data in students.items():
    print(f"{n}: Marks={data[:3]}, Avg={data[3]:.2f}, Grade={data[4]}")


    
  
