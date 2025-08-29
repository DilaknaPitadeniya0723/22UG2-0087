from flask import Flask, request, jsonify
from flask_mysqldb import MySQL
from flask_cors import CORS  # <-- import CORS
import os

app = Flask(__name__)
CORS(app)  # <-- enable CORS for all routes

# MySQL configuration from environment variables
app.config['MYSQL_HOST'] = os.environ.get('DB_HOST', 'database')
app.config['MYSQL_USER'] = os.environ.get('DB_USER', 'root')
app.config['MYSQL_PASSWORD'] = os.environ.get('DB_PASSWORD', 'password')
app.config['MYSQL_DB'] = os.environ.get('DB_NAME', 'contactdb')

mysql = MySQL(app)

@app.route('/contacts', methods=['GET'])
def get_contacts():
    cur = mysql.connection.cursor()
    cur.execute("SELECT id, name, phone FROM contacts")
    data = cur.fetchall()
    cur.close()
    # return list of dicts instead of list of tuples for easier JSON handling
    contacts = [{"id": row[0], "name": row[1], "phone": row[2]} for row in data]
    return jsonify(contacts)

@app.route('/contacts', methods=['POST'])
def add_contact():
    data = request.get_json()
    name = data.get('name')
    phone = data.get('phone')
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO contacts(name, phone) VALUES(%s, %s)", (name, phone))
    mysql.connection.commit()
    cur.close()
    return jsonify({"message": "Contact added"}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

