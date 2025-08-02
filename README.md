# 📊 Placement_Eligibility_App
This App can be used to enter the placement criteria based on which the list of students details would be displayed.
 This would also display "Student Performance Tracking" and "Interactive Analytics"

## 🚀 Features

- 🔐 Filter students by placement eligibility (e.g., problems solved, communication)
- 📊 Dashboard with 10 SQL-based insights (top students, average scores, placement stats)
- 🧠 Data generation using `Faker`
- 🗃️ MySQL database with 4 related tables: Students, Programming, SoftSkills, Placements
- 🧱 Clean code architecture using Python OOP principles

## 🛠️ Technologies Used

- [Streamlit](https://streamlit.io/)
- [MySQL](https://www.mysql.com/)
- [Python OOP](https://realpython.com/python3-object-oriented-programming/)
- [Faker Library](https://faker.readthedocs.io/)
- [Pandas](https://pandas.pydata.org/)


## 🧬 Database Schema

### 📋 Students Table
-  `name`, `age`, `gender`, `email`, `phone`, `enrollment_year`, `course_batch`, `city`, `graduation_year`

### 👨‍💻 Programming Table
- `student_id`, `language`, `problems_solved`, `certifications_earned`, `latest_project_score`

### 🧠 SoftSkills Table
- `student_id`, `communication`, `teamwork`, `presentation`, `leadership`, `critical_thinking`, `interpersonal_skills`

### 🏢 Placements Table
- `student_id`, `mock_interview_score`, `internships_completed`, `placement_status`, `company_name`, `placement_package`, `interview_rounds_cleared`, `placement_date`


## ⚙️ How to Run Locally
1. Clone the repo or download the files.
2. Create and activate a virtual environment (optional but recommended).
    python -m venv venv
3. Install dependencies:
    ```bash
    pip install -r requirements.txt
4. Update `db_config.py` with your MySQL credentials.
5. Run data generator:
    ```bash
    python Placement_db.py
    ```
6. Launch the app:
    ```bash
    streamlit run Placement_Eligibility_app.py
    ```

## 👤 Created By

Chaitanya Valeti (MAE4 [AIML-C-WD-E-B18)
Built as a Mini project for the **AIML (Artificial Intelligence & Machine Learning)** domain at GUVI (HCL Tech).