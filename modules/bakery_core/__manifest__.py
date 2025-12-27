{
    'name': 'Bakery Core',
    'version': '1.0.0',
    'category': 'Bakery',
    'summary': 'Core module for Bakery Management',
    'author': 'Your Name',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/product_views.xml',      # Action harus sebelum menu
        'views/inventory_views.xml',
        'views/order_views.xml',
        'views/menu.xml',               # Menu di akhir
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}