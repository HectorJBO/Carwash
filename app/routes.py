from flask import render_template, redirect, url_for, request 
from app import app, db
from app.forms import ClienteForm, VehiculoForm
from app.models import Cliente, Vehiculo, Lavado
from app.pagoStrategy import EstrategiaDescuento, SinDescuento, DescuentoClienteFrecuente, DescuentoPromocional, CalculadoraDescuento
from app.notificaciones import notificar_cliente
from app.BuilderRecibo import ReciboBasico, DirectorRecibo, ReciboLavado
from app.ReportesBridge import ReportePorCliente, excel, PDF

@app.route('/')
def index():
    Lavados = Lavado.query.order_by(Lavado.fecha.desc()).all()
    return render_template('index.html', Lavados=Lavados)

@app.route('/registro', methods=['GET', 'POST'])
def registro_clientes():
    
    form = ClienteForm()
    if form.validate_on_submit():
   
        nuevo_cliente = Cliente(
            nombre=form.nombre.data,
            apellido=form.apellido.data,
            numero=form.numero.data,
            correo=form.correo.data
        )

        db.session.add(nuevo_cliente)
        db.session.commit()
        return redirect(url_for('registrar_vehiculo', cliente_id=nuevo_cliente.id))

    return render_template('registrar_clientes.html', form=form)

@app.route('/clientes')
def ver_clientes():
    clientes = Cliente.query.all() 
    return render_template('Clientes.html', clientes=clientes)

@app.route('/registrar_vehiculo/<int:cliente_id>', methods=['GET', 'POST'])
def registrar_vehiculo(cliente_id):
    cliente = Cliente.query.get_or_404(cliente_id)
    form = VehiculoForm()
    
    if form.validate_on_submit():
        placa = form.placa.data
        tipo = form.tipo.data

        vehiculo_existente = Vehiculo.query.filter_by(placa=placa).first()
        if vehiculo_existente:
            return "Error: La placa ya está registrada.", 400

        nuevo_vehiculo = Vehiculo(placa=placa, tipo=tipo, cliente_id=cliente_id)
        db.session.add(nuevo_vehiculo)
        db.session.commit()

        return redirect(url_for('seleccionar_servicio', vehiculo_id=nuevo_vehiculo.id))
    
    return render_template('registro_vehiculo.html',cliente=cliente, form=form)

@app.route('/buscar_vehiculo', methods=['GET', 'POST'])
def buscar_vehiculo():
    if request.method == 'POST':
        placa = request.form['placa']
        vehiculo = Vehiculo.query.filter_by(placa=placa).first()
        
        if vehiculo:
            return redirect(url_for('seleccionar_servicio', vehiculo_id=vehiculo.id))
        else:
            return "Vehículo no encontrado", 404

    return render_template('buscador_placa.html')

@app.route('/vehiculos')
def ver_vehiculos():

    vehiculos = Vehiculo.query.all()
    return render_template('vehiculos.html', vehiculos=vehiculos)

@app.route('/lavados')
def ver_lavados():
    lavados = Lavado.query.all()
    return render_template('lavados.html', lavados=lavados)



@app.route('/agregar_servicio/<int:vehiculo_id>', methods=['GET', 'POST'])
def seleccionar_servicio(vehiculo_id):
    vehiculo = Vehiculo.query.get_or_404(vehiculo_id)
    
    if request.method == 'POST':
        tipo_servicio = request.form['tipo_servicio']
        precio = float(request.form['precio'])
        codigo_promo = request.form.get('promo', '').upper()

        lavados_anteriores = Lavado.query.filter_by(vehiculo_id=vehiculo.id).count()

        if codigo_promo == 'GTA':
            estrategia = DescuentoPromocional()
        elif lavados_anteriores > 0:
            estrategia = DescuentoClienteFrecuente()
        else: 
            estrategia = SinDescuento()

        calculadora = CalculadoraDescuento(estrategia)
        precio_final = calculadora.calcular_total(precio)


        nuevo_lavado = Lavado(tipo_servicio=tipo_servicio, precio=precio, vehiculo_id=vehiculo_id)
        db.session.add(nuevo_lavado)
        db.session.commit()

        builder = ReciboBasico()
        director = DirectorRecibo(builder)

        recibo = director.construir_recibo("Lavado y Cera", 200, 20)
        print(recibo.mostrar())
        
        return render_template('totalapagar.html', total=precio_final)
    
    return render_template('agregar_lavado.html')

@app.route('/notis', methods=['GET', 'POST'])
def lavado_terminado():
    nombre_cliente = request.form.get('nombre')
    cliente_email = request.form.get('email')
    
    mensaje = f"Hola {nombre_cliente} tu vehiculo ya esta listo para pasar a recoger"

    notificar_cliente("email", cliente_email, mensaje)

    return render_template('lavadoterminado.html', nombre = nombre_cliente)

@app.route('/reportes/clientes/pdf')
def reporte_clientes_pdf():
    reporte = ReportePorCliente(PDF())
    reporte.generar()
    return "Reporte generado en consola (PDF simulado)"

@app.route('/reportes/clientes/excel')
def reporte_clientes_excel():
    reporte = ReportePorCliente(excel())
    reporte.generar()
    return "Reporte generado en consola (Excel simulado)"