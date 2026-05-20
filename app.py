from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

DATA_FILE = "employees.json"

# Load employee data
def load_data():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r") as file:
        return json.load(file)

# Save employee data
def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

# Home route
@app.route('/')
def home():
    return jsonify({"message": "Employee Management API Running"})


# GET all employees
@app.route('/employees', methods=['GET'])
def get_employees():
    employees = load_data()
    return jsonify(employees)


# GET employee by ID
@app.route('/employees/<int:id>', methods=['GET'])
def get_employee(id):
    employees = load_data()

    for employee in employees:
        if employee["id"] == id:
            return jsonify(employee)

    return jsonify({"error": "Employee not found"}), 404


# ADD employee
@app.route('/employees', methods=['POST'])
def add_employee():
    employees = load_data()
    new_employee = request.json

    employees.append(new_employee)
    save_data(employees)

    return jsonify({"message": "Employee added successfully"})


# UPDATE employee
@app.route('/employees/<int:id>', methods=['PUT'])
def update_employee(id):
    employees = load_data()
    updated_data = request.json

    for employee in employees:
        if employee["id"] == id:
            employee.update(updated_data)
            save_data(employees)

            return jsonify({"message": "Employee updated successfully"})

    return jsonify({"error": "Employee not found"}), 404


# DELETE employee
@app.route('/employees/<int:id>', methods=['DELETE'])
def delete_employee(id):
    employees = load_data()

    for employee in employees:
        if employee["id"] == id:
            employees.remove(employee)
            save_data(employees)

            return jsonify({"message": "Employee deleted successfully"})

    return jsonify({"error": "Employee not found"}), 404


if __name__ == '__main__':
    app.run(debug=True)