import streamlit as st
import mysql.connector
from db_config import config
import pandas as pd
import matplotlib.pyplot as plt

def get_connection():
    return mysql.connector.connect(**config)

def get_languages():
    conn = get_connection()
    df = pd.read_sql("SELECT DISTINCT Language FROM Programming", conn)
    conn.close()
    return df['Language'].tolist()

def get_placement_status():
    conn = get_connection()
    df = pd.read_sql("SELECT DISTINCT Placement_Status FROM Placements", conn)
    conn.close()
    return df['Placement_Status'].tolist()

def fetch_filtered_students(problems_threshold, communication_threshold, latest_project_score, language, placement_status):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = f"""
        SELECT s.Student_id, s.Name, s.Course_Batch, p.Language, p.Problems_Solved, 
        p.Latest_Project_Score, ss.Communication, pl.Placement_Status
        FROM Students s
        JOIN Programming p ON s.Student_id = p.Student_id
        JOIN SoftSkills ss ON s.Student_id = ss.Student_id
        JOIN Placements pl ON s.Student_id = pl.Student_id
        WHERE p.Problems_Solved >= %s 
        AND ss.Communication >= %s 
        AND p.Latest_Project_Score >= %s 
        AND p.Language = %s
        AND pl.Placement_Status = %s
    """
    cursor.execute(query, (problems_threshold, communication_threshold, latest_project_score, language, placement_status))
    result = cursor.fetchall()
    conn.close()
    return pd.DataFrame(result)

# --- Streamlit UI Starts ---
st.set_page_config(page_title="Placement Eligibility App", layout="centered")
st.title("🎓 Placement Eligibility Streamlit App")

st.markdown("Filter students based on your placement eligibility criteria:")

problems_input = st.slider("Min Problems Solved", min_value=0, max_value=100, value=50)
communication_input = st.slider("Min Communication Score", min_value=0, max_value=100, value=70)
latest_project_score = st.slider("Min Project Score", min_value = 0, max_value = 100, value =60)

language = st.selectbox("Select Programming Language", get_languages())
placement_status = st.selectbox("Placement Status", get_placement_status(), index=get_placement_status().index('Ready') if 'Ready' in get_placement_status() else 0)

if st.button("🔎 Search Eligible Students"):
    df = fetch_filtered_students(problems_input, communication_input, latest_project_score, language, placement_status)
    st.subheader("📋 Eligible Students")
    if df.empty:
        st.warning("No students found matching the criteria.")
    else:
        st.success(f"{len(df)} student(s) found!")
        st.dataframe(df)
        st.markdown("---")
        st.header("📊 Placement Insights Dashboard")

def run_query(query):
    conn = get_connection()
    df = pd.read_sql(query, conn)
    conn.close()
    return df

# 1. Average programming score per batch
df1 = run_query("""
    SELECT s.Course_Batch, ROUND(AVG(p.Latest_Project_Score),2)  AS Avg_Project_Score 
        FROM Students s JOIN Programming p 
        ON s.Student_id = p.Student_id 
        GROUP BY s.Course_Batch 
        ORDER BY Avg_Project_Score DESC
""")
st.subheader("1️⃣ Average programming score per batch")
st.bar_chart(df1.set_index("Course_Batch"))

# 2. Top 5 students ready for placement
df2 = run_query("""
    SELECT * FROM Placements WHERE Placement_Status = 'Ready' 
    ORDER BY Mock_Interview_Score 
    DESC LIMIT 5
""")
st.subheader("2️⃣ Top 5 students ready for placement")
st.dataframe(df2)

# 3. Students with no soft skills training
df3 = run_query("""
    SELECT s.Name FROM Students s LEFT JOIN SoftSkills ss 
    ON s.Student_id = ss.Student_id 
    WHERE ss.Student_id IS NULL
""")
st.subheader("3️⃣ Students with no soft skills training")
st.dataframe(df3)

# 4. Students placed and their packages
df4 = run_query("""
    SELECT s.Name, pl.Company_Name, pl.Placement_Package
    FROM Students s
    JOIN Placements pl ON s.Student_id = pl.Student_id
    WHERE pl.Placement_Status = 'Placed'
    ORDER BY pl.Placement_Package DESC
""")
st.subheader("4️⃣ Students Placed and Their Packages")
st.dataframe(df4)

# 5. Highest mock interview performers
df5 = run_query("""
    SELECT s.name, pl.Mock_Interview_Score
    FROM Students s
    JOIN Placements pl ON s.Student_id = pl.Student_id
    ORDER BY pl.Mock_Interview_Score DESC
    LIMIT 5
""")
st.subheader("5️⃣ Top 5 Mock Interview Scores")
st.dataframe(df5)

# 6. Placement status breakdown
df6 = run_query("""
    SELECT placement_status, COUNT(*) AS total
    FROM Placements
    GROUP BY placement_status
""")
st.subheader("6️⃣ Placement Status Count")
labels = df6["placement_status"]
sizes = df6["total"]

fig, ax = plt.subplots()
ax.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=90)
ax.axis("equal")  # Equal aspect ratio ensures that pie is drawn as a circle.

st.pyplot(fig)

# 7. Avg problems solved per batch
df7 = run_query("""
    SELECT s.course_batch, AVG(p.problems_solved) AS avg_problems
    FROM Students s
    JOIN Programming p ON s.student_id = p.student_id
    GROUP BY s.course_batch
""")
st.subheader("7️⃣ Average Problems Solved (again for chart format)")
st.bar_chart(df7.set_index("course_batch"))

# 8. Internships per batch
df8 = run_query("""
    SELECT s.Course_Batch, SUM(pl.Internships_Completed) AS total_internships
    FROM Students s
    JOIN Placements pl ON s.Student_id = pl.Student_id
    GROUP BY s.Course_Batch
""")
st.subheader("8️⃣ Internships Completed per Batch")
st.bar_chart(df8.set_index("Course_Batch"))

# 9. Students with most certifications
df9 = run_query("""
    SELECT s.name, p.Certifications_Earned
    FROM Students s
    JOIN Programming p ON s.Student_id = p.Student_id
    ORDER BY p.Certifications_Earned DESC
    LIMIT 5
""")
st.subheader("9️⃣ Students with Most Certifications")
st.dataframe(df9)

# 10. Interview rounds vs placement
df10 = run_query("""
    SELECT placement_status, AVG(interview_rounds_cleared) AS avg_rounds
    FROM Placements
    GROUP BY placement_status
""")
st.subheader("🔟 Average Interview Rounds by Placement Status")
st.bar_chart(df10.set_index("placement_status"))
# --- End of Streamlit UI ---