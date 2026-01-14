from flask import Flask, render_template, request, redirect, url_for
import pandas as pd
import random

app = Flask(__name__)

# Load data (simulated database)
DATA_FILE = 'student_data.csv'

def load_data():
    try:
        return pd.read_csv(DATA_FILE)
    except FileNotFoundError:
        return pd.DataFrame()

def save_data(df):
    df.to_csv(DATA_FILE, index=False)

def get_risk_color(score):
    if score >= 75: return 'text-red-500', 'bg-red-500', 'At Risk'
    if score >= 50: return 'text-yellow-500', 'bg-yellow-500', 'Medium Risk'
    if score >= 25: return 'text-emerald-500', 'bg-emerald-500', 'Low Risk'
    return 'text-blue-500', 'bg-blue-500', 'Stable'

@app.route('/add_student')
def add_student():
    return render_template('add_student.html')

@app.route('/add_student', methods=['POST'])
def add_student_post():
    data = request.form
    df = load_data()
    
    # Generate random initial stats for the new student
    attendance = random.randint(50, 100)
    gpa = round(random.uniform(2.0, 4.0), 2)
    tasks = random.randint(50, 100)
    
    # Calculate risk (High score = High risk)
    # Simple logic: (100-attendance)*0.5 + (4-GPA)*25*0.3 + (100-tasks)*0.2
    risk = (100 - attendance) * 0.5 + (4.0 - gpa) * 25 * 0.3 + (100 - tasks) * 0.2
    risk_score = int(min(100, max(0, risk)))
    
    # Determine Color/Category
    # Re-use logic or just save it
    category = 'Stable'
    if risk_score >= 75: category = 'High Risk'
    elif risk_score >= 50: category = 'Medium Risk'
    elif risk_score >= 25: category = 'Low Risk'

    new_student = {
        'student_id': data['student_id'],
        'name': data['name'],
        'major': data['major'],
        'attendance_pct': attendance,
        'gpa': gpa,
        'tasks_completion': tasks,
        'risk_score': risk_score,
        'risk_category': category,
        'photo_url': "https://lh3.googleusercontent.com/aida-public/AB6AXuAMhoUjiHX_xe0IrcrqTNUkXOKR5iXZhvpRwwCw7uiTDCZAsDA4Ls100K8moOrY1SttTFd6qXHpKYyOb50xM99gqqq7T7qWyN8L9ECdtIiem8wAFnhCfDcVP2ZXliDR1qeQ_OBoWKGwpidpUhcJHIwsTXLm72XYRKwxCe-JJv9VSVXEgokuGNoSkX8Ux1DpCrKgZG2ctwfbq2Ds5pzQofZhGF__WRvsYCj6GiTZrKCqL_PgdYI5A1AsF7mqW6w77EUAztB5xhvJ2nA", # Default
        'risk_history': [risk_score] * 4 # Flat history
    }
    
    # Append
    new_df = pd.DataFrame([new_student])
    df = pd.concat([df, new_df], ignore_index=True)
    save_data(df)
    
    return redirect(url_for('manage'))

@app.route('/')
def home():
    df = load_data()
    students = df.to_dict('records')
    
    # Add display properties
    for s in students:
        s['text_color'], s['bg_color'], s['risk_label'] = get_risk_color(s['risk_score'])
        # Calculate stroke dasharray for the circle (approx circumference 100)
        # 100 is full, so 'value, 100'
        s['risk_stroke'] = f"{s['risk_score']}, 100"

    return render_template('index.html', students=students)

@app.route('/dashboard/<student_id>')
def dashboard(student_id):
    df = load_data()
    student = df[df['student_id'] == student_id].to_dict('records')
    if not student:
        return "Student not found", 404
    student = student[0]
    
    student['text_color'], student['bg_color'], student['risk_label'] = get_risk_color(student['risk_score'])
    student['risk_stroke'] = f"{student['risk_score']}, 100"
    
    # Generate Trend Line Path (Simulated)
    # SVG ViewBox 100x50. Points: roughly 4 points.
    import ast
    try:
        history = ast.literal_eval(student['risk_history']) if isinstance(student['risk_history'], str) else student['risk_history']
    except:
        history = [student['risk_score']] * 4

    # Map history to SVG coordinates (x: 0, 30, 60, 100)
    points = []
    x_steps = [0, 30, 60, 100]
    for i, score in enumerate(history[:4]):
        # y is inverted (0 is top), so 50 is bottom (score 0), 0 is top (score 100)
        # Scale score 0-100 to y 50-0
        y = 50 - (score / 2) 
        points.append(f"{x_steps[i]},{y}")
    
    trend_path = "M" + " L".join(points)
    
    return render_template('dashboard.html', student=student, trend_path=trend_path)

@app.route('/manage')
def manage():
    df = load_data()
    students = df.to_dict('records')
    return render_template('manage.html', students=students)

@app.route('/delete/<student_id>')
def delete_student(student_id):
    df = load_data()
    df = df[df['student_id'] != student_id]
    save_data(df)
    return redirect(url_for('manage'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
