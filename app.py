from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Table
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)

# Home Page
@app.route('/', methods=['GET', 'POST'])
def index():

    if request.method == 'POST':
        task_content = request.form['content']

        new_task = Task(title=task_content)

        try:
            db.session.add(new_task)
            db.session.commit()
            return redirect('/')

        except:
            return "Error adding task"

    tasks = Task.query.all()

    return render_template('index.html', tasks=tasks)

# Delete Task
@app.route('/delete/<int:id>')
def delete(id):

    task_to_delete = Task.query.get_or_404(id)

    try:
        db.session.delete(task_to_delete)
        db.session.commit()
        return redirect('/')

    except:
        return "Error deleting task"

# Run Application
if __name__ == "__main__":

    with app.app_context():
        db.create_all()

    app.run(debug=True)
