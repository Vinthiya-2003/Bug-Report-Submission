from flask import Flask, render_template, request, flash, redirect, url_for
from forms import BugReportForm
from markupsafe import escape

app = Flask(__name__)
app.secret_key = "supersecretkey"

@app.route("/", methods=["GET", "POST"])
def bug_report():
    form = BugReportForm(request.form)
    if request.method == "POST":
        if form.validate():
            name = escape(form.name.data)
            severity = form.severity.data

            # Flash message based on severity
            if severity == "low":
                flash(f"Thanks, {name}! We’ll look into this soon.", "info")
            elif severity == "medium":
                flash(f"Thanks, {name}! We’ll prioritize this bug.", "warning")
            elif severity == "high":
                flash(f"Thanks, {name}! This will be addressed immediately.", "danger")

            return redirect(url_for("bug_report"))
        else:
            flash("Please fix the errors below and submit again.", "error")

    return render_template("bug_report.html", form=form)

if __name__ == "__main__":
    app.run(debug=True)
