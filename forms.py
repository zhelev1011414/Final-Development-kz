from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Email


class AddForm(FlaskForm):
    fullname = StringField("Full Name", validators=[DataRequired()])
    email = StringField("Email", validators=[Email()])
    submit = SubmitField("Add")


class DelForm(FlaskForm):
    user_id = StringField("User ID", validators=[DataRequired()])
    submit = SubmitField("Delete")


class AddOwnerForm(FlaskForm):
    owner_name = StringField("Owner Name", validators=[DataRequired()])
    submit = SubmitField("Add Owner")
