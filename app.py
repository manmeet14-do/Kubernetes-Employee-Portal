from flask import Flask, request, render_template_string
import os

app = Flask(__name__)

FILE_PATH = "/data/notes.txt"

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Employee Portal</title>
</head>
<body>

<h1>Employee Portal</h1>

<h3>Application Details</h3>

<p><b>Company:</b> {{ company }}</p>
<p><b>Application:</b> {{ app_name }}</p>
<p><b>Environment:</b> {{ environment }}</p>
<p><b>Version:</b> {{ version }}</p>

<h3>Secret Details</h3>

<p><b>Username:</b> {{ username }}</p>
<p><b>Password:</b> ********</p>

<hr>

<h2>Add Employee Note</h2>

<form method="POST">
    <input type="text" name="note" placeholder="Enter Note" required>
    <input type="submit" value="Save">
</form>

<hr>

<h2>Saved Notes</h2>

<pre>{{ notes }}</pre>

</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        note = request.form.get("note")

        os.makedirs("/data", exist_ok=True)

        with open(FILE_PATH, "a") as file:
            file.write(note + "\n")

    notes = ""

    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r") as file:
            notes = file.read()

    return render_template_string(
        HTML,
        company=os.getenv("COMPANY"),
        app_name=os.getenv("APP_NAME"),
        environment=os.getenv("ENVIRONMENT"),
        version=os.getenv("APP_VERSION"),
        username=os.getenv("USERNAME"),
        password=os.getenv("PASSWORD"),
        notes=notes,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
