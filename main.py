from flask import Flask, render_template

from form import contactform

app = Flask(__name__)

app.secret_key = "development key"

@app.route("/", methods=["GET", "POST"])
def contact():

  form = contactform()

  if form.validate_on_submit():

   return render_template("index.html")

  return render_template("index.html", form=form)

@app.route("/success", methods=["GET", "POST"])
def success():

  return render_template("page.html")

if __name__ == "__main__":
 app.run(debug=True)