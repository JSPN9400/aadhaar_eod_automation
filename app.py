from flask import Flask, render_template, request, jsonify
import pandas as pd
import os

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# 👉 CLEAN EXCEL / CSV
df = pd.read_excel("attendance_clean.xlsx")
# अगर CSV है तो:
# df = pd.read_csv("attendance_clean.csv")

@app.route("/")
def index():
    districts = sorted(df["District"].unique())
    return render_template("form.html", districts=districts)

@app.route("/get_operators/<district>")
def get_operators(district):
    sub = df[df["District"] == district]
    return jsonify(
        sub[["OperatorID", "OperatorName"]].to_dict(orient="records")
    )

@app.route("/submit", methods=["POST"])
def submit():
    file = request.files.get("eod_file")
    if file:
        file.save(os.path.join(UPLOAD_FOLDER, file.filename))
    return "EOD Submitted Successfully"

if __name__ == "__main__":
    app.run(debug=True)
