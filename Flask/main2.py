from flask import Flask , request , jsonify
import psycopg2

app = Flask(__name__)

def get_conn():
    return psycopg2.connect("postgresql://neondb_owner:npg_lNzCXVwoa56e@ep-solitary-leaf-ai3jwkj9-pooler.c-4.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require")

# users =  [
#     {
#         "Name": "Pritam",
#         "id": 1
#     },
#     {
#         "Name": "Furqan",
#         "id": 2
#     }
# ]

@app.route('/')
def home():
    return "Hello world"

@app.route('/users')
# def get_users():
#     return jsonify(users)
def get_users():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("SELECT first_name,last_name,salary,department_id from employees")
    rows = cur.fetchall()

    users = []

    for row in rows:
        users.append(
            {
                "FirstName": row[0],
                "Last_name": row[1],
                "salary": row[2],
                "department_id": row[3]
            }
        )

    conn.close()
    
    return jsonify(users)  

if __name__ == '__main__':
    app.run(debug=True) 


#pip install flask psycopg2-binary