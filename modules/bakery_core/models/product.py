from odoo import models, fields

class BakeryProduct(models.Model):
    _name = 'bakery.product'
    _description = 'Bakery Product'
    
    name = fields.Char(string='Product Name', required=True)
    product_code = fields.Char(string='Product Code', required=True)
    product_type = fields.Selection([
        ('bread', 'Bread'),
        ('cake', 'Cake'),
        ('pastry', 'Pastry'),
        ('beverage', 'Beverage'),
    ], string='Product Type', default='bread')
    price = fields.Float(string='Price', required=True)
    cost_price = fields.Float(string='Cost Price')
    active = fields.Boolean(string='Active', default=True)