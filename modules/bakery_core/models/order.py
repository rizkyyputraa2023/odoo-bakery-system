from odoo import models, fields

class BakeryOrder(models.Model):
    _name = 'bakery.order'
    _description = 'Bakery Order'
    
    name = fields.Char(string='Order Number', required=True)
    customer_name = fields.Char(string='Customer Name', required=True)
    date = fields.Datetime(string='Date', default=fields.Datetime.now)
    total_amount = fields.Float(string='Total Amount')
    status = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('done', 'Done'),
        ('cancel', 'Cancelled'),
    ], string='Status', default='draft')