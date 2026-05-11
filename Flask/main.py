from flask import Flask, jsonify, request
import psycopg2


app = Flask(__name__)


def get_conn():
    return psycopg2.connect("postgresql://neondb_owner:npg_lNzCXVwoa56e@ep-solitary-leaf-ai3jwkj9-pooler.c-4.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require")

@app.route('/')
def home():
    return "hello world"


teachers = [
    {
        "id": 1,
        "name": "Abid Ali",
    }
]

@app.route('/users')


def get_users():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("SELECT first_name,last_name,salary,department_id from employees")
    rows = cur.fetchall()

    # users = []
    html = "<h1>Users List</h1>"

    for row in rows:
        # users.append(
        #     {
        #         "FirstName": row[0],
        #         "Last_name": row[1],
        #         "salary": row[2],
        #         "department_id": row[3]
        #     }
        # )
        html += f"""
        <o>Username = {row[0]} {row[1]}</p>
        <p>Salary: {row[2]}</p>
        <p>Department ID: {row[3]}</p>
        <hr>
        """



    conn.close()
    return html
    
@app.route('/teachers')
def get_teachers():
    return jsonify(teachers)
users = []

@app.route('/users', methods=['POST'])
def post_users():
    data = request.get_json()

    new_user = {
        "id": len(users)+1,
        "name": data["name"]
    }
    users.append(new_user)
    return jsonify({
        "message": "User added succesfully",
        "user" : new_user
    })

if __name__ == '__main__':
    app.run(debug=True)
