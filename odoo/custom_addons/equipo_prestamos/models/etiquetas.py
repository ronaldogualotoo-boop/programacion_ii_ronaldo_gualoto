from odoo import fields, models


class Etiqueta(models.Model):
    _name = 'equipo_prestamos.etiqueta'
    _description = 'Categoría de equipo'
    _order = 'name'

    codigo = fields.Char(string='Código de etiqueta')
    name = fields.Char(string='Nombre', required=True)
    description = fields.Text(string='Descripción')
    equipo_ids = fields.One2many(
        'equipo_prestamos.equipo_prestamos',
        'etiqueta_id',
        string='Equipos',
    )
    equipos_etiqueta_ids = fields.Many2many(
        'equipo_prestamos.equipo_prestamos',
        'equipo_prestamos_equipo_etiqueta_rel',
        'etiqueta_id',
        'equipo_id',
        string='Equipos etiquetados',
    )
