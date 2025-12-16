from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, FloatField, DateTimeField, SelectField
from wtforms.validators import DataRequired

class ClienteForm(FlaskForm):
    nombre = StringField('Nombre', validators=[DataRequired()])
    apellido = StringField('apellido', validators=[DataRequired()])
    numero = StringField('numero de telefono', validators=[DataRequired()])
    correo = StringField('correo electronico')
    submit = SubmitField('registrar Cliente')

class VehiculoForm(FlaskForm):
    placa = StringField('placa', validators=[DataRequired()] )
    tipo = StringField('tipo', validators=[DataRequired()])
    submit = SubmitField('registrar Vehiculo')
