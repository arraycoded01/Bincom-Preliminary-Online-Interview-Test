from flask import Flask, render_template, request
import mysql.connector

app = Flask(result)

# --------------------------------
# Database Connection
# --------------------------------
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="admin",   
        database="bincom_test"
    )

# --------------------------------
# Home Page - Select Polling Unit
# --------------------------------
@app.route("/", methods=["GET"])
def index():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT polling_unit_uniqueid, polling_unit_name FROM polling_unit")
    polling_units = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template("index.html", polling_units=polling_units)

# --------------------------------
# Display Polling Unit Result
# --------------------------------
@app.route("/result", methods=["POST"])
def result():
    polling_unit_id = request.form.get("polling_unit_id")

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    query = """
        SELECT party_abbreviation, party_score
        FROM announced_pu_results
        WHERE polling_unit_uniqueid = %s
    """
    cursor.execute(query, (polling_unit_id,))
    results = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template("result.html", results=results, polling_unit_id=polling_unit_id)


if __name__ == "__main__":
    app.run(debug=True)
