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


# Public domain / CC0 photos, so no attribution is required
CATEGORY_IMAGES = {
    'Custom Apparel': 'https://images.rawpixel.com/editor_1024/cHJpdmF0ZS9sci9pbWFnZXMvd2Vic2l0ZS8yMDIzLTA0L2JzMjIyLWltYWdlLmpwZw.jpg',
    'Corporate Merchandise': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/6/60/Lumitech_branded_merchandise_and_software_development_materials.jpg/960px-Lumitech_branded_merchandise_and_software_development_materials.jpg',
    'Signage & Displays': 'https://live.staticflickr.com/65535/51902101705_423c615701_b.jpg',
    'Business Stationery': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f2/A_notebook_with_paint_brushes.jpg/960px-A_notebook_with_paint_brushes.jpg',
    'Drinkware': 'https://live.staticflickr.com/4471/37105227423_df235c614a_b.jpg',
    'Bags & Accessories': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/b/bd/Baghashtag-Kanvas-Bez-Canta.jpg/960px-Baghashtag-Kanvas-Bez-Canta.jpg',
    'Awards & Trophies': 'https://upload.wikimedia.org/wikipedia/commons/1/1d/Smithsonian_-_NMAAHC_-_Trophy_awarded_to_golfer_Ethel_Funches_-_NMAAHC_2015.249.1ab.jpg',
    'Stickers & Labels': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/6/66/Hackover_2023_Sticker_Box.jpg/960px-Hackover_2023_Sticker_Box.jpg',
    'Event Materials': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2d/Souvenir_Wikimania_Stockholm_2019.jpg/960px-Souvenir_Wikimania_Stockholm_2019.jpg',
    'Photo Gifts': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/b/b1/Wall-Images.jpg/960px-Wall-Images.jpg',
}

PRODUCT_IMAGES = {
    'Custom Branded Crewneck Hoodie': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c2/Hoodie_m7agar.jpg/960px-Hoodie_m7agar.jpg',
    'Corporate Polo T-Shirt': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/3/32/Fumarel_piqu%C3%A9_polo_shirt.jpg/960px-Fumarel_piqu%C3%A9_polo_shirt.jpg',
    'Insulated Stainless Steel Water Bottle': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/4/45/Metal_Water_Bottles.jpeg/960px-Metal_Water_Bottles.jpeg',
    'Custom Hardcover Executive Notebook': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/d/da/Hand-notes-holding-things_%2823697679404%29.jpg/960px-Hand-notes-holding-things_%2823697679404%29.jpg',
    'Pull-Up Roll-Up Banner': 'https://live.staticflickr.com/281/32526558311_240d3e4925_b.jpg',
    'Custom Outdoor Tear-Drop Feather Flag': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/1/10/A_flurry_of_green_flags._%2816259398091%29.jpg/960px-A_flurry_of_green_flags._%2816259398091%29.jpg',
    'Business Cards (100 pack)': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6f/WMW_business_card.png/960px-WMW_business_card.png',
    'Branded Letterheads (100 pack)': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/e/eb/Jacobs_Candy_Company_New_Orleans_letterhead_November_1920.png/960px-Jacobs_Candy_Company_New_Orleans_letterhead_November_1920.png',
    'Custom Ceramic Mug': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3e/Coffee_beans_and_white_mug.jpg/960px-Coffee_beans_and_white_mug.jpg',
    'Travel Coffee Tumbler': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/6/60/Lumitech_branded_merchandise_and_software_development_materials.jpg/960px-Lumitech_branded_merchandise_and_software_development_materials.jpg',
    'Canvas Tote Bag': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/b/bd/Baghashtag-Kanvas-Bez-Canta.jpg/960px-Baghashtag-Kanvas-Bez-Canta.jpg',
    'Embroidered Baseball Cap': 'https://upload.wikimedia.org/wikipedia/commons/e/eb/Baseball_cap.jpg',
    'Crystal Glass Award': 'https://upload.wikimedia.org/wikipedia/commons/1/1d/Smithsonian_-_NMAAHC_-_Trophy_awarded_to_golfer_Ethel_Funches_-_NMAAHC_2015.249.1ab.jpg',
    'Wooden Recognition Plaque': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/1/18/021824gar015_Image_of_Curatorial_Object_%2854689673755%29.jpg/960px-021824gar015_Image_of_Curatorial_Object_%2854689673755%29.jpg',
    'Die-Cut Vinyl Stickers (50 pack)': 'https://live.staticflickr.com/5478/11223980945_e4b409aeb8_b.jpg',
    'Product Labels (100 pack)': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/7/76/Jar_filled_with_hagelslag%2C_2025%2C_Singapore.jpg/960px-Jar_filled_with_hagelslag%2C_2025%2C_Singapore.jpg',
    'Printed Lanyards (25 pack)': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f8/LinuxDay_Milano_2022_gadget_lanyard.jpg/960px-LinuxDay_Milano_2022_gadget_lanyard.jpg',
    'Invitation Cards (50 pack)': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c8/March_2019_Operation_Royal_Charm_Wedding_Invitation_%2847389166892%29.jpg/960px-March_2019_Operation_Royal_Charm_Wedding_Invitation_%2847389166892%29.jpg',
    'Framed Photo Print': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/4/42/Romanian_Revival_wooden_frame_sold_at_a_flea_markets_at_Romexpo_in_Bucharest.jpg/960px-Romanian_Revival_wooden_frame_sold_at_a_flea_markets_at_Romexpo_in_Bucharest.jpg',
    'Photo Cushion': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e9/Crochet_pillow.jpg/960px-Crochet_pillow.jpg',
}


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
        # Fills a blank image only, so one uploaded by an admin is kept
        if not category.image:
            category.image = CATEGORY_IMAGES.get(cat_name)

        for name, description, price, stock, fields in products:
            product = db.query(Product).filter(Product.name == name, Product.category_id == category.id).first()
            if not product:
                product = Product(category_id=category.id, name=name, description=description,
                                  base_price=price, stock=stock, reserved_stock=0)
                db.add(product)
                db.flush()
            if not product.image:
                product.image = PRODUCT_IMAGES.get(name)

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