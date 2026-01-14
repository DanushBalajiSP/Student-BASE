import pandas as pd
import random
from faker import Faker
import datetime

fake = Faker()
random.seed(42)

def calculate_risk_score(attendance, gpa, tasks):
    # Higher score = Higher risk
    # Weightage: Attendance (50%), GPA (30%), Tasks (20%)
    
    # Normalize inputs to 0-100 risk scale (inverted)
    risk_attendance = (100 - attendance) 
    risk_gpa = (4.0 - gpa) / 4.0 * 100
    risk_tasks = (100 - tasks) 
    
    total_risk = (risk_attendance * 0.5) + (risk_gpa * 0.3) + (risk_tasks * 0.2)
    # Add some randomness/noise
    total_risk += random.randint(-5, 5)
    return max(0, min(100, int(total_risk)))

def get_risk_category(score):
    if score >= 75:
        return 'High Risk'
    elif score >= 50:
        return 'Medium Risk'
    elif score >= 25:
        return 'Low Risk'
    else:
        return 'Stable'

def generate_data(num_students=50):
    students = []
    
    # Pre-defined photos for realism (cycling through them)
    photos = [
        "https://lh3.googleusercontent.com/aida-public/AB6AXuAMhoUjiHX_xe0IrcrqTNUkXOKR5iXZhvpRwwCw7uiTDCZAsDA4Ls100K8moOrY1SttTFd6qXHpKYyOb50xM99gqqq7T7qWyN8L9ECdtIiem8wAFnhCfDcVP2ZXliDR1qeQ_OBoWKGwpidpUhcJHIwsTXLm72XYRKwxCe-JJv9VSVXEgokuGNoSkX8Ux1DpCrKgZG2ctwfbq2Ds5pzQofZhGF__WRvsYCj6GiTZrKCqL_PgdYI5A1AsF7mqW6w77EUAztB5xhvJ2nA",
        "https://lh3.googleusercontent.com/aida-public/AB6AXuDio3XVPps2yjb_4Y4zLVs3SDX8cackgM9O6WWE0xwrKk8EC1hIhkFrcIQIFwGTckZm6XW-h98hPqOiMkH5Jyb6p_iaFzR-_93jWOz6kVcixLKWfEIKW4aAcAZaG3JuFzNxD6lqX-_Elz16Rxt-HDbA79_GNfKBGeuvBUrHEk7Is_weYgpzCRZg2WcVW430oMHqAH3bz7uzJaR_LH_vhooPfnHVXd7LvWlDvuQ2ZGsvFF5jSDVAFSUlxIwKa8z2ITgXTYWBpcn8BgU",
        "https://lh3.googleusercontent.com/aida-public/AB6AXuCJwD3DjjtTZxx8L3OU64O1g6NPGr3B_a88EbJqQTp9XzChqACzHx85creotQJ5jhj-G6z4H1pXQE6BCMdb15IcCRhibCcwwVV2kqQew9oNEbfKLmOccY4c1VgwR4MQ8EvZ_LyqqxCa__eB8t-juVYHnsOrdkitSht4V1HKFXhMDf8Dz2QVHkqox7eNX5ifFNVM1_Zld0JATAPIcyz8HZ1jtFWn47SW8OErBflMiYkfCRaGbcFNbMJmNmgiFJBvfU3exN1DOmoqMzU",
        "https://lh3.googleusercontent.com/aida-public/AB6AXuArNib237pKxm9IzcxSHjLfwqid4MLlXlJY2GeqZ92hP3MQRhyVxrxWtEP1jvUWLdRURR055i1EoZhFvxExx1IoVBjTJhF8VnjDWRKCKFYxBJJxm2md3OsOtGLYJhZIKwlyahgkY-GZ9QwoaeHejcMFjPrqa7y05JFuJI37OQL-TtDezbb7ZtOsE3PFbpvF1JlnmfAGISD-Crxhw__TuDUzKIL_Jgm6DK_pDXDNYmL9CAzLoZx1-hQnLRfiIJBQm88GfeR2_237c3w",
        "https://lh3.googleusercontent.com/aida-public/AB6AXuCxp95_HClaT7s_PHsoEdNiJ4WyBCb3Jq2A6lW4jM8t30_EDqZMuUhfl834hARqOH6z533jovvFp0HmaBeeLT92JaFe7cNkiemhlGXpIRNckKR17JvJSvFE1SReEMwdtAf6-_Mw-MbkM3LSlzXeFFEAJHBceHImrnfx7r8PcpUMwbqrOvuNg03xymQqi0Dj2bZaIj_WKrYjxDQQOjV2GanNsxBL_cRidVNcAmeZLVEr1lBJjAGJtELEkBytt6pkGup_egwiJw9pPL8"
    ]

    majors = ['Computer Science', 'Mathematics', 'Physics', 'Engineering', 'Psychology', 'Business Admin']

    for i in range(num_students):
        # Weighted random for attendance to create interesting "at risk" cases
        category_seed = random.random()
        if category_seed < 0.1: # 10% High Risk
            attendance = random.randint(40, 65)
            gpa = random.uniform(1.5, 2.5)
            tasks = random.randint(30, 60)
        elif category_seed < 0.3: # 20% Medium/Low Risk
            attendance = random.randint(65, 85)
            gpa = random.uniform(2.5, 3.2)
            tasks = random.randint(60, 80)
        else: # 70% Stable
            attendance = random.randint(85, 100)
            gpa = random.uniform(3.0, 4.0)
            tasks = random.randint(80, 100)

        risk_score = calculate_risk_score(attendance, gpa, tasks)
        risk_category = get_risk_category(risk_score)
        
        student = {
            'student_id': f'2023-{random.randint(1000, 9999)}',
            'name': fake.name(),
            'major': random.choice(majors),
            'attendance_pct': attendance,
            'gpa': round(gpa, 2),
            'tasks_completion': tasks,
            'risk_score': risk_score,
            'risk_category': risk_category,
            'photo_url': photos[i % len(photos)],
            # Historical 4-week trend (mock data)
            'risk_history': [
                max(0, min(100, risk_score + random.randint(-5, 5))) for _ in range(4)
            ]
        }
        students.append(student)
        
    df = pd.DataFrame(students)
    df.to_csv('student_data.csv', index=False)
    print(f"Generated {num_students} student records to student_data.csv")

if __name__ == "__main__":
    generate_data(50)
