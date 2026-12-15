from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Prestamo(models.Model):
    _name = 'equipo_prestamos.prestamo'
    _description = 'Préstamo de equipo'
    _order = 'fecha_prestamo desc'

    equipo_id = fields.Many2one(
        'equipo_prestamos.equipo_prestamos',
        string='Equipo',
        required=True,
        ondelete='restrict',
    )
    persona_recibe = fields.Char(string='Persona que recibe', required=True)
    fecha_prestamo = fields.Date(
        string='Fecha de préstamo',
        required=True,
        default=fields.Date.context_today,
    )
    fecha_devolucion_prevista = fields.Date(
        string='Devolución prevista',
        required=True,
    )
    fecha_devolucion_real = fields.Date(string='Devolución real')
    estado = fields.Selection(
        [('activo', 'Activo'), ('devuelto', 'Devuelto')],
        string='Estado',
        required=True,
        default='activo',
    )
    observaciones = fields.Text(string='Observaciones')
    dias_atraso = fields.Integer(
        string='Días de atraso',
        default=0,
    )

    @api.constrains('equipo_id', 'estado')
    def _check_unico_prestamo_activo(self):
        for record in self:
            if record.estado == 'activo':
                if record.equipo_id.estado == 'mantenimiento':
                    raise ValidationError(
                        'No se puede prestar un equipo en mantenimiento.'
                    )
                if self.search_count([
                    ('equipo_id', '=', record.equipo_id.id),
                    ('estado', '=', 'activo'),
                    ('id', '!=', record.id),
                ]):
                    raise ValidationError(
                        'El equipo ya tiene un préstamo activo.'
                    )

    @api.constrains(
        'fecha_prestamo',
        'fecha_devolucion_prevista',
        'fecha_devolucion_real',
    )
    def _check_fechas(self):
        for record in self:
            if (
                record.fecha_devolucion_prevista
                and record.fecha_prestamo
                and record.fecha_devolucion_prevista < record.fecha_prestamo
            ):
                raise ValidationError(
                    'La devolución prevista no puede ser anterior al préstamo.'
                )
            if (
                record.fecha_devolucion_real
                and record.fecha_prestamo
                and record.fecha_devolucion_real < record.fecha_prestamo
            ):
                raise ValidationError(
                    'La devolución real no puede ser anterior al préstamo.'
                )