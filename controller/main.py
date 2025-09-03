from odoo import http
from odoo.http import request

class ThemeStyleController(http.Controller):

    @http.route('/artify_theme/dynamic_style.css', type='http', auth='public')
    def dynamic_style(self):
        theme = request.env['artify.theme.settings'].sudo().search([('active', '=', True)], limit=1)
        primary = theme.primary_color or "#3eb0ac"
        secondary = theme.secondary_color or "#ffffff"

        css = f"""
        :root {{
            --primary-color: {primary};
            --secondary-color: {secondary};
        }}

        body {{
            background-color: var(--secondary-color);
        }}

        .btn-primary {{
            background-color: var(--primary-color) !important;
            border-color: var(--primary-color) !important;
        }}
        """

        return request.make_response(css, [('Content-Type', 'text/css')])
