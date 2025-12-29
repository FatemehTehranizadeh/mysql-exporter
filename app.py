from flask import Flask, Response
import mysql.connector
from prometheus_client import Counter, generate_latest
import os

app = Flask(__name__)

query_counter = Counter('db_query_total', 'Total number of DB queries')

@app.route("/")
def hello():
    return "MySQL Monitoring App is running!"

@app.route("/query")
def query_db():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )
        cursor = connection.cursor()


        # Create a table 
        cursor.execute("Create table if not exists " \
        "test_table (" \
        "id INT PRIMARY KEY AUTO_INCREMENT, " \
        "name VARCHAR(50)" \
        ",age INT);")

        # Insert some data to table
        people = [("Alice", 25), ("Bob", 28), ("Charlie", 22), ("Diana", 27), ("Ethan", 29), ("Fiona", 24)]
        for person in people:
            cursor.execute("INSERT INTO test_table (name, age) VALUES (%s, %s);", person) 

        # Display the table    
        cursor.execute("SELECT * FROM test_table;")
        result = cursor.fetchall()
        cursor.close()
        connection.close()
        query_counter.inc()
        return f"Query result: {result}"
    except Exception as e:
        return f"Error: {e}", 500

@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype='text/plain')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=True)
