from flask_wtf import FlaskForm

from wtforms import StringField, IntegerField, TextAreaField, SubmitField, RadioField, SelectField
from wtforms.validators import DataRequired

class contactform(FlaskForm):
    name=StringField("candidate name",validators=[DataRequired(message="Please enter your name")])
    gender=RadioField("Gender",choices=[("m","Male"),("F","Female")])
    address=TextAreaField("Address")
    age=IntegerField("age")
    language=SelectField("Programming languages",choices=[("Java","Java"),("Python","Python")])
    submit=SubmitField("submit")