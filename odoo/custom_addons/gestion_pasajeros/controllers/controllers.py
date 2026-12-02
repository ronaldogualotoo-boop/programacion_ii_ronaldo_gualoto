# from odoo import http


# class GestionPasajeros(http.Controller):
#     @http.route('/gestion_pasajeros/gestion_pasajeros', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/gestion_pasajeros/gestion_pasajeros/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('gestion_pasajeros.listing', {
#             'root': '/gestion_pasajeros/gestion_pasajeros',
#             'objects': http.request.env['gestion_pasajeros.gestion_pasajeros'].search([]),
#         })

#     @http.route('/gestion_pasajeros/gestion_pasajeros/objects/<model("gestion_pasajeros.gestion_pasajeros"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('gestion_pasajeros.object', {
#             'object': obj
#         })

