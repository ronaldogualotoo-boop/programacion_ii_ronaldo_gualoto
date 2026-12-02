from odoo import api, fields, models


class EquipoPrestamos(models.Model):
    _name = 'equipo_prestamos.equipo_prestamos'
    _description = 'Equipo de préstamos'

    name = fields.Char(string='Nombre', required=True)
    marca_id = fields.Many2one(
        'equipo_prestamos.marca',
        string='Marca',
    )
    value = fields.Integer(string='Valor')
    value2 = fields.Float(
        string='Porcentaje',
        compute='_compute_value_pc',
        store=True,
    )
    description = fields.Text(string='Descripción')

    @api.depends('value')
    def _compute_value_pc(self):
        for record in self:
            record.value2 = float(record.value or 0) / 100