from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, TextAreaField, SelectField, DateField
from wtforms.validators import DataRequired, NumberRange, Length

class DeliveryForm(FlaskForm):
    stock_id = SelectField('Stock Item', coerce=int, validators=[DataRequired()])
    quantity = IntegerField('Quantity', validators=[DataRequired(), NumberRange(min=1)])
    destination = StringField('Destination', validators=[DataRequired(), Length(min=2, max=100)])
    delivery_date = DateField('Delivery Date', validators=[DataRequired()])
    notes = TextAreaField('Notes', validators=[Length(max=500)])

class DamageReportForm(FlaskForm):
    stock_id = SelectField('Stock Item', coerce=int, validators=[DataRequired()])
    quantity_damaged = IntegerField('Quantity Damaged', validators=[DataRequired(), NumberRange(min=1)])
    description = TextAreaField('Description', validators=[DataRequired(), Length(min=10, max=1000)])
    reported_date = DateField('Reported Date', validators=[DataRequired()])