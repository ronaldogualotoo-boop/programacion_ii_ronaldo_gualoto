from odoo import fields, models


class Marca(models.Model):
    _name = 'equipo_prestamos.marca'
    _description = 'Marca de equipo'
    _order = 'name'

    name = fields.Char(string='Nombre', required=True)
    equipo_ids = fields.One2many(
        'equipo_prestamos.equipo_prestamos',
        'marca_id',
        string='Equipos',
    )
