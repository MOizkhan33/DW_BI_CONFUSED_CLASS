import streamlit as st
import pandas as pd

st.set_page_config(page_title="GPA Calculator", layout="centered")
st.title("🎓 GPA Calculator")

# Number of courses
courses = st.number_input("Enter number of courses:", min_value=1, max_value=20, value=1, step=1)

st.markdown("---")

data = []

# Taking input for each course
for i in range(courses):
    st.subheader(f"Course {i + 1}")
    col1, col2 = st.columns(2)

    with col1:
        course_name = st.text_input(f"Course name", key=f"name_{i}")
        credit_hours = st.number_input(f"Credit hours", min_value=0.0, value=3.0, step=0.5, key=f"credit_{i}")

    with col2:
        obtained_marks = st.number_input(f"Obtained marks", min_value=0.0, value=0.0, key=f"obtained_{i}")
        total_marks = st.number_input(f"Total marks", min_value=0.1, value=100.0, key=f"total_{i}")

    data.append([course_name if course_name else f"Course {i + 1}", credit_hours, obtained_marks, total_marks])

st.markdown("---")

# Calculate button
if st.button("Calculate GPA", type="primary"):

    total_points = 0
    total_credits = 0
    results = []

    for course in data:
        course_name, credit_hours, obtained_marks, total_marks = course

        # Calculate percentage
        percentage = (obtained_marks / total_marks) * 100

        # Grade and grade point
        if percentage >= 90:
            grade_point, grade = 4.0, "A"
        elif percentage >= 85:
            grade_point, grade = 4.0, "A-"
        elif percentage >= 80:
            grade_point, grade = 3.3, "B+"
        elif percentage >= 75:
            grade_point, grade = 3.0, "B"
        elif percentage >= 70:
            grade_point, grade = 2.7, "B-"
        elif percentage >= 65:
            grade_point, grade = 2.3, "C+"
        elif percentage >= 60:
            grade_point, grade = 2.0, "C"
        elif percentage >= 55:
            grade_point, grade = 1.0, "D"
        else:
            grade_point, grade = 0.0, "F"

        # Quality points
        points = credit_hours * grade_point
        total_points += points
        total_credits += credit_hours

        results.append({
            "Course": course_name,
            "Credit": credit_hours,
            "Obtained": obtained_marks,
            "Total": total_marks,
            "Percentage": round(percentage, 2),
            "Grade": grade,
            "Point": grade_point
        })

    # Display results table
    st.subheader("📊 Results")
    df = pd.DataFrame(results)
    st.dataframe(df, use_container_width=True, hide_index=True)

    # Final GPA
    if total_credits > 0:
        gpa = total_points / total_credits
        st.success(f"### Your Final GPA is: {gpa:.2f}")
    else:
        st.warning("No credit hours were entered.")
