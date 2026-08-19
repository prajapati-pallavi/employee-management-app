from flask import Flask, render_template

app = Flask(__name__)

employees = [
    {
        "id": 101,
        "name": "Vinod",
        "department": "DevOps",
        "role": "DevOps Engineer"
    },
    {
        "id": 102,
        "name": "Rahul",
        "department": "Testing",
        "role": "QA Engineer"
    },
    {
        "id": 103,
        "name": "Priya",
        "department": "Development",
        "role": "Software Engineer"
    },
    {
        "id": 104,
        "name": "Amit",
        "department": "Cloud",
        "role": "Cloud Engineer"
    }
]


@app.route("/")
def home():
    return render_template("index.html", employees=employees)


@app.route("/health")
def health():
    return "Employee Management App is UP"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
