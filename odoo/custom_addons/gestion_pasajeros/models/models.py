from odoo import fields, models


class Pasajero(models.Model):
    _name = 'gestion_pasajeros.pasajero'
    _description = 'Pasajero'
    _rec_name = 'nombre'
    _order = 'apellido, nombre'

    nombre = fields.Char(string='Nombre', required=True)
    apellido = fields.Char(string='Apellido', required=True)
    identificacion = fields.Char(string='Cédula o pasaporte', required=True)
    nacionalidad = fields.Char(string='Nacionalidad')
    fecha_nacimiento = fields.Date(string='Fecha de nacimiento')
    genero = fields.Selection([
        ('masculino', 'Masculino'),
        ('femenino', 'Femenino'),
        ('otro', 'Otro'),
    ], string='Género')
    correo = fields.Char(string='Correo electrónico')
    telefono = fields.Char(string='Teléfono')
    observaciones = fields.Text(string='Observaciones')