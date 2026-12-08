from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Boleto(models.Model):
    _name = 'gestion_boletos.boleto'
    _description = 'Boleto de vuelo'
    _rec_name = 'codigo'
    _order = 'fecha_reserva desc'

    codigo = fields.Char(string='Código de boleto', required=True, copy=False)
    pasajero_id = fields.Many2one(
        'gestion_pasajeros.pasajero',
        string='Pasajero',
        required=True,
        ondelete='restrict',
    )
    vuelo_id = fields.Many2one(
        'gestion_vuelos.vuelo',
        string='Vuelo',
        required=True,
        ondelete='restrict',
    )
    asiento = fields.Char(string='Asiento', required=True)
    clase = fields.Selection([
        ('economica', 'Económica'),
        ('ejecutiva', 'Ejecutiva'),
        ('primera', 'Primera'),
    ], string='Clase', required=True, default='economica')
    precio = fields.Float(string='Precio', required=True, digits=(10, 2))
    fecha_reserva = fields.Date(
        string='Fecha de reserva',
        required=True,
        default=fields.Date.context_today,
    )
    estado = fields.Selection([
        ('reservado', 'Reservado'),
        ('confirmado', 'Confirmado'),
        ('cancelado', 'Cancelado'),
    ], string='Estado', required=True, default='reservado')

    _sql_constraints = [
        (
            'codigo_boleto_unico',
            'unique(codigo)',
            'El código de boleto debe ser único.',
        ),
    ]

    @api.constrains('vuelo_id', 'asiento', 'estado')
    def _check_asiento_disponible(self):
        estados_activos = ['reservado', 'confirmado']
        for record in self:
            if record.estado not in estados_activos:
                continue
            if self.search_count([
                ('vuelo_id', '=', record.vuelo_id.id),
                ('asiento', '=ilike', record.asiento),
                ('estado', 'in', estados_activos),
                ('id', '!=', record.id),
            ]):
                raise ValidationError(
                    'Ese asiento ya está reservado para este vuelo.'
                )

    @api.constrains('vuelo_id', 'estado')
    def _check_capacidad_vuelo(self):
        estados_activos = ['reservado', 'confirmado']
        for record in self:
            if record.estado not in estados_activos:
                continue
            boletos_activos = self.search_count([
                ('vuelo_id', '=', record.vuelo_id.id),
                ('estado', 'in', estados_activos),
                ('id', '!=', record.id),
            ])
            if boletos_activos >= record.vuelo_id.capacidad:
                raise ValidationError(
                    'El vuelo ya no tiene capacidad disponible.'
                )

    @api.constrains('precio')
    def _check_precio(self):
        for record in self:
            if record.precio < 0:
                raise ValidationError('El precio no puede ser negativo.')
