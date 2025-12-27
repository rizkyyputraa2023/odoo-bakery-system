from odoo import models, fields

class BakeryInventory(models.Model):
    _name = 'bakery.inventory'
    _description = 'Bakery Inventory'
    
    name = fields.Char(string='Reference', required=True)
    product_id = fields.Many2one('bakery.product', string='Product', required=True)
    quantity = fields.Float(string='Quantity', required=True)
    date = fields.Date(string='Date', default=fields.Date.today)
    notes = fields.Text(string='Notes')