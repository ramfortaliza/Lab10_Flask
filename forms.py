from flask_wtf import FlaskForm 
from wtforms import StringField, PasswordField, SubmitField 
from wtforms.validators import InputRequired, Email, Length 

class RegisterForm(FlaskForm): 
    # Constraints: Required, Valid Email format, Max 50 chars
    email = StringField('Email',description="Your school email address", validators=[InputRequired(), Email(), Length(max=50)])
    # Constraints: Required, Min 4 chars (for security)
    password = PasswordField('Password',validators=[InputRequired(), Length(min=4)]) 
    submit = SubmitField('Register') 
class LoginForm(FlaskForm): 
    # Adding Email validator here keeps it consistent with RegisterForm
    email = StringField('Email',description="Your school email address",validators=[InputRequired(), Email()])
    password = PasswordField('Password', validators=[InputRequired()]) 
    submit = SubmitField('Login')