from flask import Flask, request, jsonify
from flask_cors import CORS
from models import db, Course, User

app = Flask(__name__)
CORS(app)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///courses.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

# === CRUD для Course ===
@app.route('/courses', methods=['GET'])
def get_courses():
    courses = Course.query.all()
    return jsonify([{'id': c.id, 'title': c.title, 'description': c.description, 'duration_hours': c.duration_hours} for c in courses])

@app.route('/courses/<int:id>', methods=['GET'])
def get_course(id):
    c = Course.query.get_or_404(id)
    return jsonify({'id': c.id, 'title': c.title, 'description': c.description, 'duration_hours': c.duration_hours})

@app.route('/courses', methods=['POST'])
def create_course():
    data = request.json
    new_course = Course(title=data['title'], description=data['description'], duration_hours=data['duration_hours'])
    db.session.add(new_course)
    db.session.commit()
    return jsonify({'id': new_course.id}), 201

@app.route('/courses/<int:id>', methods=['PUT'])
def update_course(id):
    c = Course.query.get_or_404(id)
    data = request.json
    c.title = data.get('title', c.title)
    c.description = data.get('description', c.description)
    c.duration_hours = data.get('duration_hours', c.duration_hours)
    db.session.commit()
    return jsonify({'message': 'updated'})

@app.route('/courses/<int:id>', methods=['DELETE'])
def delete_course(id):
    c = Course.query.get_or_404(id)
    db.session.delete(c)
    db.session.commit()
    return jsonify({'message': 'deleted'})

# === CRUD для User (минимум) ===
@app.route('/users', methods=['GET'])
def get_users():
    users = User.query.all()
    return jsonify([{'id': u.id, 'name': u.name, 'email': u.email} for u in users])

@app.route('/users', methods=['POST'])
def create_user():
    data = request.json
    new_user = User(name=data['name'], email=data['email'])
    db.session.add(new_user)
    db.session.commit()
    return jsonify({'id': new_user.id}), 201

if __name__ == '__main__':
    app.run(debug=True)