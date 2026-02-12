from flask import Flask, redirect, url_for, render_template, request

app = Flask(__name__)

@app.route("/")
def welcome():
    return render_template("index.html")


@app.route("/success/<int:score>")
def success(score):
    return render_template("result.html", result=score)


@app.route("/fail/<int:score>")
def fail(score):
    return render_template("result.html", result=score)


# Result checker
@app.route("/submit", methods=["GET", "POST"])
def submit():
    if request.method == "POST":
        science = float(request.form.get("science", 0))
        maths = float(request.form.get("maths", 0))
        c = float(request.form.get("c", 0))
        data_science = float(request.form.get("datascience", 0))

        total_score = int((science + maths + c + data_science) / 4)

        if total_score >= 50:
            return redirect(url_for("success", score=total_score))
        else:
            return redirect(url_for("fail", score=total_score))

    return redirect(url_for("welcome"))


if __name__ == "__main__":
    app.run(debug=True)
