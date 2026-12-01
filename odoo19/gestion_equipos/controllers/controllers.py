# from odoo import http


# class GestionEquipos(http.Controller):
#     @http.route('/gestion_equipos/gestion_equipos', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/gestion_equipos/gestion_equipos/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('gestion_equipos.listing', {
#             'root': '/gestion_equipos/gestion_equipos',
#             'objects': http.request.env['gestion_equipos.gestion_equipos'].search([]),
#         })

#     @http.route('/gestion_equipos/gestion_equipos/objects/<model("gestion_equipos.gestion_equipos"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('gestion_equipos.object', {
#             'object': obj
#         })

