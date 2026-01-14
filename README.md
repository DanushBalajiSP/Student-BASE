# Student BASE - Student Risk Analyzer

A Flask-based web application to manage student data and analyze dropout risk using a scoring algorithm.

## Features

- **Student Dashboard**: View all students with their risk status (Stable, Low, Medium, High).
- **Risk Analysis**: Calculates risk scores based on attendance, GPA, and task completion.
- **Trend Visualization**: Displays simulated risk history trends for each student.
- **Student Management**: Add new students and delete existing records.
- **Responsive Design**: Built with TailwindCSS, supporting both light and dark modes.

## Prerequisites

- Python 3.x
- pip (Python package manager)

## Installation

1. Clone the repository or navigate to the project directory:
   ```bash
   cd "Student BASE"
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the Flask application:
   ```bash
   python app.py
   ```

2. Open your web browser and navigate to:
   [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Project Structure

- `app.py`: Main Flask application file.
- `templates/`: HTML templates for the application.
- `student_data.csv`: Database file storing student records.
- `requirements.txt`: List of Python dependencies.

## License

This project is open-source and available for educational purposes.
