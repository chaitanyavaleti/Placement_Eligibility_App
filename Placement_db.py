import mysql.connector
from db_config import config
from faker import Faker
import random

fake = Faker()

class DBConnection:
    def __init__(self, config):
       self.conn = mysql.connector.connect(**config)
       self.cursor = self.conn.cursor()

    def close(self):
        self.cursor.close()
        self.conn.close()


class StudentDB(DBConnection):
    def __init__(self, config):
        super().__init__(config)
        self.create_table()
    
    def create_table(self):
        self.cursor.execute('''
            create table IF NOT EXISTS Students (
                Student_id INT AUTO_INCREMENT PRIMARY KEY,
                Name VARCHAR(100) NOT NULL,
                Age  INT,
                Gender ENUM('Male', 'Female', 'Other') NOT NULL,
                Email VARCHAR(60),
                Phone BIGINT,
                Enrollment_Year YEAR NOT NULL,
                Course_Batch  VARCHAR(50) NOT NULL, 
                City  VARCHAR(100) NOT NULL,
                Graduation_Year YEAR NOT NULL
                )AUTO_INCREMENT = 1;
        ''')
        self.conn.commit()

    def add_student(self, name, age, gender, email, contact, enrollment_year, batch_id, city, grad_year):
        self.cursor.execute("""
            INSERT INTO Students (Name, Age, Gender, Email, Phone, Enrollment_Year, Course_Batch, City, Graduation_Year)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (name, age, gender, email, contact, enrollment_year, batch_id, city, grad_year))
        self.conn.commit()
        return self.cursor.lastrowid


    def insert_fake_student_data(self):
        name = fake.name()
        age = random.randint(20, 50)
        gender = random.choice(['Male', 'Female', 'Other'])
        email = fake.ascii_email()
        contact = int(fake.msisdn()[:10])
        enrollment_year = random.randint(2010, 2025)
        batch = f"GUVI-{random.randint(1, 5)}"
        city = fake.city()
        grad_year = enrollment_year + 4

        student_id =  self.add_student(name, age, gender, email, contact, enrollment_year, batch, city, grad_year)

        return student_id


class Programming(StudentDB):
    def __init__(self, config):
        super().__init__(config)
        self.create_programming_table()
    
    def create_programming_table(self):
        self.cursor.execute('''
            create table IF NOT EXISTS Programming (
                Programming_id INT AUTO_INCREMENT PRIMARY KEY,
                Student_id INT NOT NULL,
                Language VARCHAR(50) NOT NULL,
                Problems_Solved INT DEFAULT 0,
                Assessments_Completed INT DEFAULT 0,
                Mini_Projects INT DEFAULT 0,
                Certifications_Earned INT DEFAULT 0,
                Latest_Project_Score DECIMAL(5,2) DEFAULT 0.00 CHECK (Latest_Project_Score BETWEEN 0.00 AND 100.00),
                FOREIGN KEY (Student_id) REFERENCES Students(Student_id)
                )AUTO_INCREMENT = 1;
        ''')
        self.conn.commit()

    def student_exists(self, student_id):
        self.cursor.execute("SELECT 1 FROM Students WHERE Student_id = %s", (student_id,))
        return self.cursor.fetchone() is not None

    def add_programming_data(self, student_id, language, problems_solved, assessments_count, mini_projects_count, certifications_earned, latest_project_score):

        if student_id is None or not self.student_exists(student_id):
            print(f"❌ Skipping: student_id {student_id} not found in Students table.")
            return None

        self.cursor.execute("""
            INSERT INTO Programming (Student_id, Language, Problems_Solved, Assessments_Completed, Mini_Projects, Certifications_Earned, Latest_Project_Score)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (student_id, language, problems_solved, assessments_count, mini_projects_count, certifications_earned, latest_project_score))
        
        self.conn.commit()
        return self.cursor.lastrowid


    def insert_fake_programmaing_data(self, student_id):
        student_id = student_id
        language = random.choice(['Python', 'SQL', 'JavaScript','C++','C'])
        problems_solved = random.randint(10, 100)
        assessments_count = random.randint(1, 10)
        mini_projects_count = random.randint(0, 5)
        certifications_earned = random.randint(0, 3)
        latest_project_score = random.uniform(0, 100)
        self.add_programming_data(student_id, language, problems_solved, assessments_count, mini_projects_count, certifications_earned, latest_project_score)

class SoftSkills(StudentDB):
    def __init__(self, config):
        super().__init__(config)
        self.create_softskills_table()
    
    def create_softskills_table(self):
        self.cursor.execute('''
            create table IF NOT EXISTS SoftSkills (
                Soft_Skill_id  INT AUTO_INCREMENT PRIMARY KEY,
                Student_id INT NOT NULL,
                Communication DECIMAL(5,2) DEFAULT 0.00 CHECK (Communication BETWEEN 0.00 AND 100.00),
                Teamwork DECIMAL(5,2) DEFAULT 0.00 CHECK (Teamwork BETWEEN 0.00 AND 100.00),
                Presentation DECIMAL(5,2) DEFAULT 0.00 CHECK (Presentation BETWEEN 0.00 AND 100.00),
                Leadership DECIMAL(5,2) DEFAULT 0.00 CHECK (Leadership BETWEEN 0.00 AND 100.00),
                Critical_Thinking DECIMAL(5,2) DEFAULT 0.00 CHECK (Critical_Thinking BETWEEN 0.00 AND 100.00),
                Interpersonal_Skills DECIMAL(5,2) DEFAULT 0.00 CHECK (Interpersonal_Skills BETWEEN 0.00 AND 100.00),
                FOREIGN KEY (Student_id) REFERENCES Students(Student_id)
                )AUTO_INCREMENT = 1;
        ''')
        self.conn.commit()

    def student_exists(self, student_id):
        self.cursor.execute("SELECT 1 FROM Students WHERE Student_id = %s", (student_id,))
        return self.cursor.fetchone() is not None

    def add_softskills_data(self, student_id, communication, teamwork, presentation, leadership, critical_thinking, interpersonal_skills):

        if student_id is None or not self.student_exists(student_id):
            print(f"❌ Skipping: student_id {student_id} not found in Students table.")
            return None

        self.cursor.execute("""
            INSERT INTO SoftSkills (Student_id, Communication, Teamwork, Presentation, Leadership, Critical_Thinking, Interpersonal_Skills)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (student_id, communication, teamwork, presentation, leadership, critical_thinking, interpersonal_skills))
        
        self.conn.commit()
        return self.cursor.lastrowid


    def insert_fake_softskills_data(self, student_id):
        student_id = student_id
        communication = random.uniform(0, 100)
        teamwork = random.uniform(0, 100)
        presentation = random.uniform(0, 100)
        leadership = random.uniform(0, 100)
        critical_thinking = random.uniform(0, 100) 
        interpersonal_skills = random.uniform(0, 100)
        self.add_softskills_data(student_id, communication, teamwork, presentation, leadership, critical_thinking, interpersonal_skills)

class Placements(StudentDB):
    def __init__(self, config):
        super().__init__(config)
        self.create_placements_table()
    
    def create_placements_table(self):
        self.cursor.execute('''
            create table IF NOT EXISTS Placements  (
                Placement_id INT AUTO_INCREMENT PRIMARY KEY,
                Student_id INT NOT NULL,
                Mock_Interview_Score DECIMAL(5,2) DEFAULT 0.00 CHECK (Mock_Interview_Score BETWEEN 0.00 AND 100.00),
                Internships_Completed INT DEFAULT 0,
                Placement_Status ENUM('Ready', 'Not Ready', 'Placed') DEFAULT 'Not Ready' NOT NULL,
                Company_Name VARCHAR(100) DEFAULT NULL,
                Placement_Package DECIMAL(10,2) DEFAULT 0.00,
                Interview_Rounds_Cleared INT DEFAULT 0,
                Placement_Date DATE DEFAULT NULL,
                FOREIGN KEY (Student_id) REFERENCES Students(Student_id)
                )AUTO_INCREMENT = 1;
        ''')
        self.conn.commit()

    def student_exists(self, student_id):
        self.cursor.execute("SELECT 1 FROM Students WHERE Student_id = %s", (student_id,))
        return self.cursor.fetchone() is not None

    def add_placements_data(self, student_id, mock_score, internships_completed, placement_status, company_name, placement_package, interview_rounds_cleared, placement_date):

        if student_id is None or not self.student_exists(student_id):
            print(f"❌ Skipping: student_id {student_id} not found in Students table.")
            return None

        self.cursor.execute("""
            INSERT INTO Placements (Student_id, Mock_Interview_Score, Internships_Completed, Placement_Status, Company_Name, Placement_Package, Interview_Rounds_Cleared, Placement_Date)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (student_id, mock_score, internships_completed, placement_status, company_name, placement_package, interview_rounds_cleared, placement_date))
        
        self.conn.commit()
        return self.cursor.lastrowid


    def insert_fake_placements_data(self, student_id):
        student_id = student_id
        mock_score = random.uniform(40, 100)
        internships_completed = random.randint(0, 4)
        placement_status = random.choice(['Ready', 'Not Ready', 'Placed'])
        company_name = fake.company() if placement_status == 'Placed' else None
        placement_package = round(random.uniform(3.0, 15.0), 2) if placement_status == 'Placed' else None
        interview_rounds_cleared = random.randint(0, 5)
        placement_date = fake.date_this_decade() if placement_status == 'Placed' else None
        
        self.add_placements_data(student_id, mock_score, internships_completed, placement_status, company_name, placement_package, interview_rounds_cleared, placement_date)


def insert_fake_data(num_records=100):
    st = StudentDB(config)
    pro = Programming(config)
    sk = SoftSkills(config)
    plc = Placements(config)

    for _ in range(num_records):
        last_student_id = st.insert_fake_student_data()
        pro.insert_fake_programmaing_data(last_student_id)
        sk.insert_fake_softskills_data(last_student_id)
        plc.insert_fake_placements_data(last_student_id)
    
    st.close()
    pro.close()
    sk.close()
    plc.close()


if __name__ == '__main__':
    insert_fake_data(100)
    print("✅ 100 fake student records inserted successfully into MySQL!")
   