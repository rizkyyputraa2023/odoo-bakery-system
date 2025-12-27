# 🍞 Odoo Bakery System

Modern Bakery Management System built with Odoo 17.

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- Git (optional)

### Installation
1. Clone this repository (or download)
2. Navigate to project folder:
   ```bash
   cd odoo-bakery-system
Start the services:

bash
docker-compose up -d
Wait 1-2 minutes for services to initialize

Access Odoo at: http://localhost:8069

First Time Setup in Odoo
Create a new database (e.g., bakerold)

Master Password: admin123 (from configuration)

Fill in your email and password

Go to Apps → Update Apps List

Search for "Bakery Core" and install it

📁 Project Structure
text
odoo-bakery-system/
├── modules/           # Custom Odoo modules
│   └── bakery_core/  # Core bakery management module
│       ├── models/   # Database models (Python)
│       ├── views/    # User interface (XML)
│       └── security/ # Access controls
├── data/             # Auto-generated: database & files
├── setup/            # Configuration files
├── docker-compose.yml # Docker orchestration
└── README.md         # This file
🛠 Development Commands
bash
# Start services
docker-compose up -d

# Stop services
docker-compose down

# View Odoo logs
docker-compose logs -f odoo

# View PostgreSQL logs
docker-compose logs -f postgres

# Restart Odoo only
docker-compose restart odoo

# Access Odoo container shell
docker-compose exec odoo bash

# Backup database
docker-compose exec postgres pg_dump -U odoo bakery_db > backup.sql
🍰 Features
Product Management: Bread, cakes, pastries, beverages

Inventory Tracking: Stock levels and adjustments

Order Processing: Customer orders and sales

Bakery-specific workflows

🔧 Configuration
Edit setup/odoo.conf for Odoo settings or docker-compose.yml for Docker settings.

🆘 Troubleshooting
"localhost didn't send any data"
bash
docker-compose restart odoo
docker-compose logs odoo
Module not appearing in Apps
bash
docker-compose restart odoo
# Then update apps list in Odoo web interface
Port 8069 already in use
Edit docker-compose.yml and change 8069 to another port (e.g., 8070:8069)

📞 Support
For issues or questions, please contact the development team.

📄 License
[Your License Here]