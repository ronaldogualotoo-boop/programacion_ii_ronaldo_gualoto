from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError


class EquipoPrestamos(models.Model):
    _name = 'equipo_prestamos.equipo_prestamos'
    _description = 'Equipo de préstamos'

    codigo_equipo = fields.Char(
        string='Código de equipo',
        readonly=True,
        copy=False,
        index=True,
    )
    name = fields.Char(string='Nombre', required=True)
    marca_id = fields.Many2one(
        'equipo_prestamos.marca',
        string='Marca',
    )
    etiqueta_id = fields.Many2one(
        'equipo_prestamos.etiqueta',
        string='Categoría',
    )
    etiqueta_ids = fields.Many2many(
        'equipo_prestamos.etiqueta',
        'equipo_prestamos_equipo_etiqueta_rel',
        'equipo_id',
        'etiqueta_id',
        string='Etiquetas',
    )
    value = fields.Integer(string='Valor')
    value2 = fields.Float(
        string='Porcentaje',
        compute='_compute_value_pc',
        store=True,
    )
    description = fields.Text(string='Descripción')
    estado = fields.Selection(
        [
            ('disponible', 'Disponible'),
            ('mantenimiento', 'En mantenimiento'),
        ],
        string='Estado',
        required=True,
        default='disponible',
    )
    prestamos_ids = fields.One2many(
        'equipo_prestamos.prestamo',
        'equipo_id',
        string='Historial de préstamos',
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('codigo_equipo'):
                codigo = self.env['ir.sequence'].next_by_code(
                    'equipo_prestamos.equipo'
                )
                if not codigo:
                    raise UserError(
                        'No se encontró la secuencia para generar el código '
                        'del equipo.'
                    )
                vals['codigo_equipo'] = codigo
        return super().create(vals_list)

    def init(self):
        self.env.cr.execute("""
            UPDATE equipo_prestamos_equipo_prestamos
               SET codigo_equipo = CASE
                       WHEN codigo_equipo IS NULL OR codigo_equipo = ''
                       THEN 'EQP-LEGACY-' || id::text
                       ELSE codigo_equipo
                   END,
                   estado = CASE
                       WHEN estado IN ('disponible', 'mantenimiento')
                       THEN estado
                       ELSE 'disponible'
                   END
             WHERE codigo_equipo IS NULL
                OR codigo_equipo = ''
                OR estado IS NULL
                OR estado NOT IN ('disponible', 'mantenimiento')
        """)

    @api.constrains('estado')
    def _check_estado_sin_prestamo_activo(self):
        for record in self:
            if record.estado == 'mantenimiento' and self.env[
                'equipo_prestamos.prestamo'
            ].search_count([
                ('equipo_id', '=', record.id),
                ('estado', '=', 'activo'),
            ]):
                raise ValidationError(
                    'No se puede poner en mantenimiento un equipo con un '
                    'préstamo activo.'
                )

    @api.depends('value')
    def _compute_value_pc(self):
        for record in self:
            record.value2 = float(record.value or 0) / 100