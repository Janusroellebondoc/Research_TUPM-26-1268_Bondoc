import os
import pandas as pd

from flask import Flask, render_template, redirect, url_for, request, flash
from flask_login import (
    LoginManager, login_user, login_required,
    logout_user
)
from werkzeug.security import generate_password_hash, check_password_hash

from forms import RegisterForm, LoginForm
from models import db, User, Student


# Initialize Flask application
app = Flask(__name__, instance_relative_config=True)

# Configuration
os.makedirs(app.instance_path, exist_ok=True)

app.config['SECRET_KEY'] = os.environ.get(
    'SECRET_KEY', 'dev-key-change-before-submission'
)

app.config['SQLALCHEMY_DATABASE_URI'] = (
    'sqlite:///' + os.path.join(app.instance_path, 'app.db')
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db.init_app(app)

# Initialize login manager
login_manager = LoginManager(app)
login_manager.login_view = 'login'


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# Home page
@app.route('/')
def home():
    return render_template('home.html')

# About page
@app.route('/dashboard')
@login_required
def dashboard():
    project_folder = os.path.dirname(os.path.abspath(__file__))
    dataset_file = os.path.join(
        project_folder, 'dataset', 'inference_latency.csv'
    )

    df = pd.read_csv(dataset_file)

    average_latency = df['latency_ms'].mean()
    median_latency = df['latency_ms'].median()
    maximum_latency = df['latency_ms'].max()
    p95_latency = df['latency_ms'].quantile(0.95)
    spike_count = (df['latency_ms'] > p95_latency).sum()

    return render_template(
        'dashboard.html',
        total_records=len(df),
        average_latency=round(average_latency, 2),
        median_latency=round(median_latency, 2),
        maximum_latency=round(maximum_latency, 2),
        p95_latency=round(p95_latency, 2),
        spike_count=int(spike_count)
    )
@app.route('/about')
def about():
    return render_template('about.html')


# Contact page
@app.route('/contact')
def contact():
    return render_template('contact.html')


# Register new user
@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()

    if form.validate_on_submit():
        existing_user = User.query.filter_by(
            email=form.email.data
        ).first()

        if existing_user:
            flash("Email already registered.")
            return redirect(url_for('register'))

        hashed_pw = generate_password_hash(form.password.data)

        user = User(
            email=form.email.data,
            password=hashed_pw
        )

        db.session.add(user)
        db.session.commit()

        flash("Registration successful!")
        return redirect(url_for('login'))

    return render_template('register.html', form=form)


# Login existing user
@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()

    if form.validate_on_submit():
        user = User.query.filter_by(
            email=form.email.data
        ).first()

        if user and check_password_hash(
            user.password, form.password.data
        ):
            login_user(user)
            flash("Logged in successfully.")
            return redirect(url_for('students'))

        flash("Invalid email or password.")

    return render_template('login.html', form=form)


# Logout user (POST only)
@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.')
    return redirect(url_for('home'))


# Display all students
@app.route('/students')
@login_required
def students():
    student_list = Student.query.order_by(Student.full_name).all()
    return render_template('students.html', students=student_list)


# Add new student (POST only)
@app.route('/add-student', methods=['POST'])
@login_required
def add_student():
    name = request.form.get('name', '').strip()
    email = request.form.get('email', '').strip()

    if not name or not email:
        flash("Please provide both name and email.")
        return redirect(url_for('students'))

    existing_student = Student.query.filter_by(
        email=email
    ).first()

    if existing_student:
        flash("Student email already exists.")
        return redirect(url_for('students'))

    student = Student(full_name=name, email=email)

    db.session.add(student)
    db.session.commit()

    flash("Student added successfully.")
    return redirect(url_for('students'))


# Delete a student (POST only)
@app.route('/delete-student/<int:id>', methods=['POST'])
@login_required
def delete_student(id):
    student = Student.query.get_or_404(id)

    db.session.delete(student)
    db.session.commit()

    flash("Student deleted successfully.")
    return redirect(url_for('students'))


# Custom 404 error page
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404


# Run application
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)