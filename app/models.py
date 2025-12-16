from app import db
from datetime import datetime
from sqlalchemy import String
from app.pagoStrategy import EstrategiaDescuento

class Cliente(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(String(50), nullable=False)
    apellido = db.Column(String(50), nullable=False)
    numero = db.Column(String(13), nullable=False)
    correo = db.Column(String(100))
    vehiculos = db.relationship('Vehiculo', backref='cliente', lazy=True)

class Vehiculo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    placa = db.Column(String(20), unique=True, nullable=False)
    tipo = db.Column(String(20))
    cliente_id = db.Column(db.Integer, db.ForeignKey('cliente.id'), nullable=False)
    lavados = db.relationship('Lavado', backref='vehiculo', lazy=True)

class Lavado(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.DateTime, default=datetime.utcnow)
    tipo_servicio = db.Column(db.String(100), nullable=False)
    precio = db.Column(db.Float, nullable=False)
    vehiculo_id = db.Column(db.Integer, db.ForeignKey('vehiculo.id'), nullable=False)

