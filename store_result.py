from flask import Flask, render_template, request, jsonify
import mysql.connector
import datetime

app = Flask(result)


# ---------------- DATABASE CONNECTION ----------------
def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="admin",
        database="bincom_test"
    )


# ---------------- LOAD STATES ----------------
@app.route("/new_polling_unit", methods=["GET"])
def new_polling_unit():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT state_id, state_name FROM states")
    states = cursor.fetchall()

    cursor.close()
    db.close()
    return render_template("new_polling_unit.html", states=states)


# ---------------- AJAX: LOAD LGAs BY STATE ----------------
@app.route("/get_lgas/<state_id>")
def get_lgas(state_id):
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT lga_id, lga_name FROM lga WHERE state_id = %s", (state_id,))
    lgas = cursor.fetchall()

    cursor.close()
    db.close()

    return jsonify(lgas)


# ---------------- AJAX: LOAD WARDS BY LGA ----------------
@app.route("/get_wards/<lga_id>")
def get_wards(lga_id):
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT ward_id, ward_name FROM ward WHERE lga_id = %s", (lga_id,))
    wards = cursor.fetchall()

    cursor.close()
    db.close()

    return jsonify(wards)


# ---------------- SAVE NEW POLLING UNIT + RESULTS ----------------
@app.route("/save_polling_unit", methods=["POST"])
def save_polling_unit():
    state_id = request.form["state_id"]
    lga_id = request.form["lga_id"]
    ward_id = request.form["ward_id"]
    unit_name = request.form["unit_name"]

    db = get_db()
    cursor = db.cursor()

    # Insert NEW polling unit
    cursor.execute("""
        INSERT INTO polling_unit (polling_unit_name, ward_id, lga_id, state_id)
        VALUES (%s, %s, %s, %s)
    """, (unit_name, ward_id, lga_id, state_id))

    polling_unit_uniqueid = cursor.lastrowid

    # Save each party score
    for key, score in request.form.items():
        if key.startswith("party_"):
            party = key.split("_")[1]
            cursor.execute("""
                INSERT INTO announced_pu_results
                (polling_unit_uniqueid, party_abbreviation, party_score, date_entered)
                VALUES (%s, %s, %s, %s)
            """, (polling_unit_uniqueid, party, score, datetime.datetime.now()))

    db.commit()
    cursor.close()
    db.close()

    return "New polling unit and party results have been saved successfully!"
    

# ---------------- RUN APP ----------------
if result == "__main__":
    app.run(debug=True)
