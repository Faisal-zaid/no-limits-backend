import os
from dotenv import load_dotenv
from passlib.context import CryptContext
from models import Category, Product, ProductField, ProductFieldOption, Session, User

load_dotenv()

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")


CATALOGUE = [
    # (category, subheading, description, products)
    # product: (name, description, price, stock, fields)
    # field: (label, type, required, placeholder, dropdown options)
    ('Custom Apparel', 'Branded Clothing & Workwear', 'High-quality custom printed and embroidered clothing for teams, brands, and events.', [
        ('Custom Branded Crewneck Hoodie', 'Premium heavy-cotton hoodie with screen-printed or embroidered logo options.', 3500, 50, [
            ('Size', 'dropdown', True, None, ['S', 'M', 'L', 'XL', 'XXL']),
            ('Colour', 'dropdown', True, None, ['Black', 'White', 'Navy Blue', 'Red', 'Grey']),
            ('Upload your logo or artwork', 'image', False, None, []),
        ]),
        ('Corporate Polo T-Shirt', 'Breathable cotton-blend polo shirt ideal for staff uniforms and event branding.', 1800, 100, [
            ('Size', 'dropdown', True, None, ['S', 'M', 'L', 'XL', 'XXL']),
            ('Colour', 'dropdown', True, None, ['Black', 'White', 'Navy Blue', 'Red', 'Grey']),
            ('Upload your logo or artwork', 'image', False, None, []),
        ]),
    ]),
    ('Corporate Merchandise', 'Promotional Items & Swag', 'Everyday branded gifts and office accessories customized with your corporate identity.', [
        ('Insulated Stainless Steel Water Bottle', '500ml double-wall vacuum flask with laser-engraved or UV-printed logo.', 2200, 75, [
            ('Colour', 'dropdown', True, None, ['Black', 'White', 'Navy Blue', 'Red', 'Grey']),
            ('Name to engrave', 'text', False, None, []),
        ]),
        ('Custom Hardcover Executive Notebook', 'A5 faux-leather notebook with foil-stamped or embossed company branding.', 1200, 120, [
            ('Colour', 'dropdown', True, None, ['Black', 'White', 'Navy Blue', 'Red', 'Grey']),
            ('Upload your logo or artwork', 'image', False, None, []),
        ]),
    ]),
    ('Signage & Displays', 'Event & Retail Branding', 'Large format prints and banners for exhibitions, retail spaces, and corporate events.', [
        ('Pull-Up Roll-Up Banner', 'Standard 85x200cm retractable display banner with high-resolution full-color print.', 6500, 30, [
            ('Banner text', 'textarea', True, None, []),
            ('Upload your logo or artwork', 'image', False, None, []),
        ]),
        ('Custom Outdoor Tear-Drop Feather Flag', 'Weather-resistant promotional flag with double-sided custom graphic printing.', 8000, 20, [
            ('Height', 'dropdown', True, None, ['2.5m', '3.5m', '4.5m']),
            ('Upload your logo or artwork', 'image', False, None, []),
        ]),
    ]),
    ('Business Stationery', 'Office Print Essentials', 'Printed stationery that keeps your business looking consistent.', [
        ('Business Cards (100 pack)', 'Full-colour double-sided cards on 350gsm stock.', 1500, 200, [
            ('Finish', 'dropdown', True, None, ['Matte', 'Gloss']),
            ('Full name', 'text', True, None, []),
            ('Job title', 'text', False, None, []),
            ('Phone number', 'number', True, '0712345678', []),
        ]),
        ('Branded Letterheads (100 pack)', 'A4 letterheads printed on 100gsm paper.', 2000, 150, [
            ('Company name', 'text', True, None, []),
            ('Upload your logo or artwork', 'image', False, None, []),
        ]),
    ]),
    ('Drinkware', 'Mugs & Tumblers', 'Personalised cups for the office, gifts, and events.', [
        ('Custom Ceramic Mug', '11oz ceramic mug with wraparound print.', 700, 200, [
            ('Mug colour', 'dropdown', True, None, ['White', 'Black inside', 'Red inside']),
            ('Text on mug', 'text', False, None, []),
            ('Upload your logo or artwork', 'image', False, None, []),
        ]),
        ('Travel Coffee Tumbler', '400ml insulated tumbler with leak-resistant lid.', 1600, 80, [
            ('Colour', 'dropdown', True, None, ['Black', 'White', 'Navy Blue', 'Red', 'Grey']),
            ('Upload your logo or artwork', 'image', False, None, []),
        ]),
    ]),
    ('Bags & Accessories', 'Carry Your Brand', 'Branded bags, caps, and everyday accessories.', [
        ('Canvas Tote Bag', 'Durable cotton canvas bag with screen printing.', 900, 150, [
            ('Bag colour', 'dropdown', True, None, ['Natural', 'Black']),
            ('Upload your logo or artwork', 'image', False, None, []),
        ]),
        ('Embroidered Baseball Cap', 'Adjustable cap with embroidered logo.', 1000, 120, [
            ('Colour', 'dropdown', True, None, ['Black', 'White', 'Navy Blue', 'Red', 'Grey']),
            ('Embroidery text', 'text', False, None, []),
        ]),
    ]),
    ('Awards & Trophies', 'Recognise Achievement', 'Engraved awards for staff, schools, and sports.', [
        ('Crystal Glass Award', 'Engraved crystal award in a presentation box.', 4500, 25, [
            ('Recipient name', 'text', True, None, []),
            ('Award message', 'textarea', True, None, []),
            ('Award date', 'date', False, None, []),
        ]),
        ('Wooden Recognition Plaque', 'Hardwood plaque with an engraved metal plate.', 3000, 40, [
            ('Recipient name', 'text', True, None, []),
            ('Plaque message', 'textarea', True, None, []),
        ]),
    ]),
    ('Stickers & Labels', 'Packaging & Promotion', 'Custom cut stickers and product labels.', [
        ('Die-Cut Vinyl Stickers (50 pack)', 'Waterproof vinyl stickers cut to your shape.', 1200, 150, [
            ('Size', 'dropdown', True, None, ['5cm', '7cm', '10cm']),
            ('Upload your logo or artwork', 'image', False, None, []),
        ]),
        ('Product Labels (100 pack)', 'Self-adhesive labels for jars, bottles, and boxes.', 1000, 150, [
            ('Shape', 'dropdown', True, None, ['Round', 'Square', 'Rectangle']),
            ('Label text', 'text', False, None, []),
            ('Upload your logo or artwork', 'image', False, None, []),
        ]),
    ]),
    ('Event Materials', 'Make Events Memorable', 'Printed items for conferences, weddings, and launches.', [
        ('Printed Lanyards (25 pack)', 'Polyester lanyards with full-length branding.', 2500, 60, [
            ('Colour', 'dropdown', True, None, ['Black', 'White', 'Navy Blue', 'Red', 'Grey']),
            ('Printed text', 'text', True, None, []),
            ('Event date', 'date', False, None, []),
        ]),
        ('Invitation Cards (50 pack)', 'Premium printed invitations with envelopes.', 3500, 60, [
            ('Event title', 'text', True, None, []),
            ('Event date', 'date', False, None, []),
            ('Invitation wording', 'textarea', True, None, []),
        ]),
    ]),
    ('Photo Gifts', 'Personal Keepsakes', 'Turn favourite photos into gifts.', [
        ('Framed Photo Print', 'High-quality print in a ready-to-hang frame.', 1800, 50, [
            ('Frame size', 'dropdown', True, None, ['A5', 'A4', 'A3']),
            ('Upload your photo', 'image', False, None, []),
        ]),
        ('Photo Cushion', 'Soft cushion printed with your photo.', 1500, 40, [
            ('Upload your photo', 'image', False, None, []),
            ('Personal message', 'textarea', False, None, []),
        ]),
    ]),
]


def create_admin(db):
    if not ADMIN_USERNAME or not ADMIN_EMAIL or not ADMIN_PASSWORD:
        print("Skipping admin creation: ADMIN_USERNAME, ADMIN_EMAIL, or ADMIN_PASSWORD not set in environment.")
        return

    existing_user = (
        db.query(User)
        .filter(User.username == ADMIN_USERNAME)
        .first()
    )

    if existing_user:
        if existing_user.role == "admin":
            print("Admin already exists.")
            return

        existing_user.role = "admin"
        db.commit()
        print(f"User '{ADMIN_USERNAME}' has been promoted to admin.")
        return

    hashed_password = pwd_context.hash(ADMIN_PASSWORD)

    admin = User(
        username=ADMIN_USERNAME,
        email=ADMIN_EMAIL,
        hashed_password=hashed_password,
        role="admin"
    )

    db.add(admin)
    db.commit()
    db.refresh(admin)

    print(f"Admin '{admin.username}' created successfully.")


def create_test_customer(db):
    # Only created when all three variables are set, so production stays clean
    username = os.getenv("TEST_CUSTOMER_USERNAME")
    email = os.getenv("TEST_CUSTOMER_EMAIL")
    password = os.getenv("TEST_CUSTOMER_PASSWORD")
    if not username or not email or not password:
        return

    if db.query(User).filter((User.username == username) | (User.email == email)).first():
        return

    db.add(User(username=username, email=email, hashed_password=pwd_context.hash(password), role="customer"))
    db.commit()
    print(f"Test customer '{username}' created.")


def seed_categories_and_products(db):
    # Only adds what is missing, so it is safe to run on every start
    for cat_name, subheading, cat_description, products in CATALOGUE:
        category = db.query(Category).filter(Category.name == cat_name).first()
        if not category:
            category = Category(name=cat_name, subheading=subheading, description=cat_description)
            db.add(category)
            db.flush()

        for name, description, price, stock, fields in products:
            product = db.query(Product).filter(Product.name == name, Product.category_id == category.id).first()
            if not product:
                product = Product(category_id=category.id, name=name, description=description,
                                  base_price=price, stock=stock, reserved_stock=0)
                db.add(product)
                db.flush()

            for label, field_type, required, placeholder, options in fields:
                field = db.query(ProductField).filter(ProductField.product_id == product.id, ProductField.label == label).first()
                if not field:
                    field = ProductField(product_id=product.id, label=label, field_type=field_type,
                                         required=required, placeholder=placeholder)
                    db.add(field)
                    db.flush()

                for value in options:
                    if not db.query(ProductFieldOption).filter(ProductFieldOption.field_id == field.id, ProductFieldOption.value == value).first():
                        db.add(ProductFieldOption(field_id=field.id, value=value))

    db.commit()


def seed_database():
    db = Session()
    try:
        print("Starting database seeding...")
        create_admin(db)
        create_test_customer(db)
        seed_categories_and_products(db)
        print("Database seeding completed successfully.")
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()