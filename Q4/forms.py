from wtforms import Form, StringField, TextAreaField, RadioField
from wtforms.validators import DataRequired, Email, Length

class BugReportForm(Form):
    name = StringField("Name", validators=[DataRequired(message="Name is required")])
    email = StringField("Email", validators=[
        DataRequired(message="Email is required"),
        Email(message="Please enter a valid email address")
    ])
    description = TextAreaField("Bug Description", validators=[
        DataRequired(message="Bug description is required"),
        Length(min=10, message="Description must be at least 10 characters")
    ])
    severity = RadioField("Severity", choices=[
        ("low", "Low"),
        ("medium", "Medium"),
        ("high", "High")
    ], validators=[DataRequired(message="Please select a severity level")])
