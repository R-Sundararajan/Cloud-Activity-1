from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    name = request.form.get("name", "")

    return render_template_string("""
        <!DOCTYPE html>
        <html>
        <head>
            <title>My Cloud App</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    text-align: center;
                    margin-top: 100px;
                }
                input, button {
                    padding: 10px;
                    font-size: 16px;
                }
            </style>
        </head>
        <body>
            <h1>Welcome to My Cloud App</h1>
            <form method="POST">
                <input type="text" name="name"
                       placeholder="Enter your name" required>
                <button type="submit">Submit</button>
            </form>

            {% if name %}
                <h2>Hello, {{ name }}!</h2>
            {% endif %}
        </body>
        </html>
    """, name=name)
