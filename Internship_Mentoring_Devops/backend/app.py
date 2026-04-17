from flask import Flask, request, jsonify
from flask_cors import CORS
import psycopg2
import time

app = Flask(__name__)
CORS(app)


while True:
    try:
        conn = psycopg2.connect(
            host="db",
            database="mydb",
            user="user",
            password="pass"
        )
        print("Connected to DB ✅")
        break
    except:
        print("Waiting for DB...")
        time.sleep(2)



@app.route('/')
def home():
    return "Backend is running ✅"



@app.route('/login', methods=['POST'])
def login():
    data = request.json

    username = data.get('username')
    password = data.get('password')

    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO login_users (username, password) VALUES (%s, %s)",
            (username, password)
        )
        conn.commit()
        cur.close()

        return jsonify({"message": "Login stored successfully!"})

    except Exception as e:
        return jsonify({"error": str(e)}), 500



@app.route('/register', methods=['POST'])
def register():
    data = request.json

    try:
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO intern_applications
            (name, email, gender, role, experience, resume, reason)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            data.get('name'),
            data.get('email'),
            data.get('gender'),
            data.get('role'),
            data.get('experience'),
            data.get('resume'),
            data.get('reason')
        ))

        conn.commit()
        cur.close()

        return jsonify({"message": "Registered successfully!"})

    except Exception as e:
        return jsonify({"error": str(e)}), 500



if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)