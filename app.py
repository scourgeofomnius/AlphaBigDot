from flask import Flask, request, render_template_string
import subprocess


app = Flask(__name__)

HTML_TEMPLATE = """
<!doctype html>
<html>
    <head>
        <title>Flask Text Input</title>
    </head>
    <body>
        <h1>Enter some text</h2>
        <p>+p at the beginning will set a priority message</p>
        <p>-p at the beginning will delete a priority message</p>
        <form method="POST">
            <input type="text" name="user_input" required>
            <button type="submit">Submit</button>
        </form>
        {% if user_text %}
            <h3>You entered: {{ user_text }}</h3>
        {% endif %}
    </body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    user_text = ""
    if request.method == "POST":
        user_text = request.form.get("user_input")
        args = ['python', 'C:\\Users\\josep\\Documents\\Programming\\Abd120\\adb120.py']
        for text in user_text.split():
            args.append(text)
        #print(user_text)
        subprocess.run(args, capture_output=True, text=True, check=True)
        #subprocess.run("python  multiline.py " + user_text)
    return render_template_string(HTML_TEMPLATE, user_text=user_text)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True, threaded=True)