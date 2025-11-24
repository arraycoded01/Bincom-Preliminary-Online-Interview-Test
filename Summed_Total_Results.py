from flask import Flask, render_template, request
import mysql.connector

app = Flask(result)

# ---------- DATABASE CONNECTION ----------
def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="admin",
        database="bincom_test"
    )

# ---------- PAGE TO SELECT LGA ----------
@app.route("/lga", methods=["GET"])
def select_lga():
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT lga_id, lga_name FROM lga")
    lgas = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template("select_lga.html", lgas=lgas)

# ---------- SUMMED RESULT FOR SELECTED LGA ----------
@app.route("/lga_result", methods=["GET"])
def lga_result():
    lga_id = request.args.get("lga_id")

    if not lga_id:
        return "LGA ID not supplied"

    db = get_db()
    cursor = db.cursor(dictionary=True)

    # SUM party scores across ALL polling units inside this LGA
    cursor.execute("""
        SELECT apr.party_abbreviation, SUM(apr.party_score) AS total_score
        FROM announced_pu_results apr
        JOIN polling_unit pu
            ON apr.polling_unit_uniqueid = pu.uniqueid
        WHERE pu.lga_id = %s
        GROUP BY apr.party_abbreviation
        ORDER BY apr.party_abbreviation
    """, (lga_id,))

    results = cursor.fetchall()

    # Fetch LGA name
    cursor.execute("SELECT lga_name FROM lga WHERE lga_id = %s", (lga_id,))
    lga = cursor.fetchone()

    cursor.close()
    db.close()

    return render_template("lga_result.html",
                           lga=lga,
                           results=results)

# ---------- RUN SERVER ----------
if result == "__main__":
    app.run(debug=True)
