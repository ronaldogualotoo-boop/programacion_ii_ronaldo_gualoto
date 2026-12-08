from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Vuelo(models.Model):
    _name = 'gestion_vuelos.vuelo'
    _description = 'Vuelo'
    _rec_name = 'codigo'
    _order = 'fecha_salida desc'

    codigo = fields.Char(string='Código de vuelo', required=True, copy=False)
    aerolinea = fields.Char(string='Aerolínea', required=True)
    origen = fields.Char(string='Origen', required=True)
    destino = fields.Char(string='Destino', required=True)
    fecha_salida = fields.Datetime(string='Salida', required=True)
    fecha_llegada = fields.Datetime(string='Llegada', required=True)
    capacidad = fields.Integer(string='Capacidad', required=True, default=1)
    estado = fields.Selection([
        ('programado', 'Programado'),
        ('retrasado', 'Retrasado'),
        ('cancelado', 'Cancelado'),
        ('completado', 'Completado'),
    ], string='Estado', required=True, default='programado')

    _sql_constraints = [
        (
            'codigo_vuelo_unico',
            'unique(codigo)',
            'El código de vuelo debe ser único.',
        ),
    ]

    @api.constrains('fecha_salida', 'fecha_llegada')
    def _check_fechas_vuelo(self):
        for record in self:
            if (
                record.fecha_salida
                and record.fecha_llegada
                and record.fecha_llegada <= record.fecha_salida
            ):
                raise ValidationError(
                    'La llegada debe ser posterior a la salida.'
                )

    @api.constrains('capacidad')
    def _check_capacidad(self):
        for record in self:
            if record.capacidad <= 0:
                raise ValidationError('La capacidad debe ser mayor que cero.')
