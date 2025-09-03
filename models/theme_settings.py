from odoo import models, fields

class ArtifyThemeSettings(models.Model):
    _name = 'artify.theme.settings'
    _description = 'Artify Theme Settings'
    _rec_name = 'theme_name'

    theme_name = fields.Char("Theme Name")
    primary_color = fields.Char("Primary Color", default="#3eb0ac")
    secondary_color = fields.Char("Secondary Color", default="#ffffff")
    active = fields.Boolean(default=True)
