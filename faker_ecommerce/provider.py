from faker.providers import BaseProvider, ElementsType


# UPU S10 service-indicator first letters for international items: parcel post (C), EMS (E),
# tracked letter (L), registered letter (R), other letter post (U), and insured letter (V).
# J, K, S, T, and W are reserved by the standard and never appear.
S10_SERVICE_LETTERS = ("C", "E", "L", "R", "U", "V")
S10_WEIGHTS = (8, 6, 4, 2, 3, 5, 9, 7)


def s10_check_digit(serial: str) -> int:
    """The UPU S10 check digit of an eight-digit serial number."""
    check = 11 - sum(int(digit) * weight for digit, weight in zip(serial, S10_WEIGHTS, strict=True)) % 11
    return {10: 0, 11: 5}.get(check, check)


def mod10_check_digit(digits: str) -> int:
    """The GS1 mod-10 check digit USPS appends to an IMpb tracking number: weights 3, 1, 3, ... from the right."""
    total = sum(int(digit) * (3 if index % 2 == 0 else 1) for index, digit in enumerate(reversed(digits)))
    return -total % 10


class EcommerceProvider(BaseProvider):
    """Faker provider for generating e-commerce fake data."""

    product_categories: ElementsType[str] = (
        "Electronics",
        "Clothing",
        "Home & Garden",
        "Sports & Outdoors",
        "Health & Beauty",
        "Toys & Games",
        "Books",
        "Automotive",
        "Groceries",
        "Pet Supplies",
        "Office Supplies",
        "Jewelry",
        "Music & Movies",
        "Baby Products",
        "Tools & Hardware",
        "Kitchen & Dining",
        "Furniture",
        "Shoes",
        "Watches",
        "Computers & Tablets",
        "Smartphones",
        "Cameras & Photography",
        "Video Games",
        "Arts & Crafts",
        "Musical Instruments",
        "Smart Home",
        "Luggage & Travel",
        "Appliances",
        "Party Supplies",
        "Collectibles",
    )

    product_adjectives: ElementsType[str] = (
        "Premium",
        "Professional",
        "Deluxe",
        "Ultra",
        "Classic",
        "Modern",
        "Vintage",
        "Eco-Friendly",
        "Organic",
        "Wireless",
        "Portable",
        "Compact",
        "Heavy-Duty",
        "Lightweight",
        "Waterproof",
        "Smart",
        "Ergonomic",
        "High-Performance",
        "Limited Edition",
        "Handcrafted",
    )

    brand_names: ElementsType[str] = (
        "Apple",
        "Samsung",
        "Sony",
        "Nike",
        "Adidas",
        "Amazon Basics",
        "Bose",
        "LG",
        "Dell",
        "HP",
        "Lenovo",
        "Logitech",
        "JBL",
        "Canon",
        "Philips",
        "Panasonic",
        "Dyson",
        "KitchenAid",
        "Cuisinart",
        "Levi's",
        "Xiaomi",
        "ASUS",
        "Anker",
        "Garmin",
        "Nintendo",
        "Microsoft",
        "New Balance",
        "Puma",
        "The North Face",
        "Nespresso",
    )

    product_types: ElementsType[str] = (
        "Headphones",
        "Laptop",
        "Smartphone",
        "Tablet",
        "Smartwatch",
        "Speaker",
        "Camera",
        "Monitor",
        "Keyboard",
        "Mouse",
        "Backpack",
        "Sneakers",
        "Jacket",
        "Blender",
        "Coffee Maker",
        "Vacuum Cleaner",
        "Air Purifier",
        "Water Bottle",
        "Fitness Tracker",
        "Gaming Chair",
        "Wireless Earbuds",
        "Air Fryer",
        "Robot Vacuum",
        "Power Bank",
        "Webcam",
        "Drone",
        "E-Reader",
        "Yoga Mat",
        "Electric Toothbrush",
        "Desk Lamp",
    )

    product_materials: ElementsType[str] = (
        "Cotton",
        "Leather",
        "Stainless Steel",
        "Bamboo",
        "Silicone",
        "Aluminum",
        "Titanium",
        "Carbon Fiber",
        "Ceramic",
        "Glass",
        "Wood",
        "Polyester",
        "Nylon",
        "Wool",
        "Cashmere",
        "Recycled Plastic",
    )

    shipping_carriers: ElementsType[str] = (
        "UPS",
        "FedEx",
        "USPS",
        "DHL",
        "Amazon Logistics",
        "Royal Mail",
        "Canada Post",
        "Australia Post",
        "China Post",
        "Japan Post",
        "Deutsche Post",
        "La Poste",
        "Correos",
        "PostNL",
        "Hermes",
        "GLS",
        "TNT",
        "Purolator",
        "OnTrac",
        "LaserShip",
        "Correios",
        "DPD",
        "Evri",
        "InPost",
        "SF Express",
        "Yamato Transport",
        "Aramex",
        "Poste Italiane",
    )

    payment_methods: ElementsType[str] = (
        "Credit Card",
        "Debit Card",
        "PayPal",
        "Apple Pay",
        "Google Pay",
        "Amazon Pay",
        "Stripe",
        "Klarna",
        "Afterpay",
        "Affirm",
        "Venmo",
        "Bank Transfer",
        "Cash on Delivery",
        "Cryptocurrency",
        "Gift Card",
        "Store Credit",
        "Buy Now Pay Later",
        "Shop Pay",
        "Zip",
        "Sezzle",
        "Pix",
        "Alipay",
        "WeChat Pay",
        "iDEAL",
        "UPI",
        "Cash App Pay",
        "Samsung Pay",
        "Mercado Pago",
        "Revolut Pay",
    )

    order_statuses: ElementsType[str] = (
        "Pending",
        "Processing",
        "Confirmed",
        "Shipped",
        "In Transit",
        "Out for Delivery",
        "Delivered",
        "Cancelled",
        "Refunded",
        "Returned",
        "On Hold",
        "Backordered",
        "Partially Shipped",
        "Awaiting Payment",
        "Payment Failed",
        "Ready for Pickup",
        "Delivery Attempted",
        "Held at Customs",
        "Delayed",
        "Return in Transit",
    )

    customer_types: ElementsType[str] = (
        "Guest",
        "Registered",
        "VIP",
        "Gold Member",
        "Platinum Member",
        "Prime",
        "Wholesale",
        "Business",
        "Loyalty Member",
        "First-Time Buyer",
        "Returning Customer",
        "Subscriber",
    )

    return_reasons: ElementsType[str] = (
        "Defective",
        "Wrong Size",
        "Wrong Color",
        "Changed Mind",
        "Not as Described",
        "Arrived Too Late",
        "Better Price Found",
        "Duplicate Order",
        "Wrong Item Received",
        "Quality Not as Expected",
        "Missing Parts",
        "Damaged in Shipping",
        "No Longer Needed",
        "Ordered by Mistake",
        "Gift Return",
    )

    coupon_prefixes: ElementsType[str] = (
        "SAVE",
        "DEAL",
        "PROMO",
        "DISCOUNT",
        "SUMMER",
        "WINTER",
        "SPRING",
        "FALL",
        "FLASH",
        "VIP",
        "WELCOME",
        "FREESHIP",
        "EXTRA",
        "HOLIDAY",
        "SALE",
        "BLACK",
        "CYBER",
        "NEW",
        "FIRST",
        "LUCKY",
    )

    def product_category(self) -> str:
        return self.random_element(self.product_categories)

    def brand_name(self) -> str:
        return self.random_element(self.brand_names)

    def product_name(self, include_brand: bool = False) -> str:
        adjective = self.random_element(self.product_adjectives)
        product_type = self.random_element(self.product_types)
        if include_brand:
            brand = self.random_element(self.brand_names)
            return f"{brand} {adjective} {product_type}"
        return f"{adjective} {product_type}"

    def product_description(self) -> str:
        adjective = self.random_element(self.product_adjectives)
        material = self.random_element(self.product_materials)
        product_type = self.random_element(self.product_types)
        return f"A {adjective.lower()} {product_type.lower()} made with high-quality {material.lower()}."

    def shipping_carrier(self) -> str:
        return self.random_element(self.shipping_carriers)

    def payment_method(self) -> str:
        return self.random_element(self.payment_methods)

    def order_status(self) -> str:
        return self.random_element(self.order_statuses)

    def customer_type(self) -> str:
        return self.random_element(self.customer_types)

    def return_reason(self) -> str:
        return self.random_element(self.return_reasons)

    def sku(self) -> str:
        letters = "".join(self.random_uppercase_letter() for _ in range(3))
        numbers = str(self.random_int(min=1000, max=9999))
        suffix = "".join(self.random_uppercase_letter() for _ in range(2))
        return f"{letters}-{numbers}-{suffix}"

    def order_id(self) -> str:
        return f"ORD-{self.random_int(min=100000000, max=999999999)}"

    # Postal operators whose tracking numbers are UPU S10 identifiers, with the ISO 3166-1
    # country code that ends them.
    s10_country_codes: dict[str, str] = {
        "Correios": "BR",
        "Correos": "ES",
        "Royal Mail": "GB",
    }

    def tracking_number(self, carrier: str | None = None) -> str:
        carrier = carrier or self.random_element(self.shipping_carriers)
        if carrier == "UPS":
            alpha = "".join(self.random_uppercase_letter() for _ in range(4))
            return f"1Z{alpha}{self.random_int(min=1000000000, max=9999999999)}"
        if carrier == "FedEx":
            return str(self.random_int(min=100000000000, max=999999999999))
        if carrier == "USPS":
            # USPS Tracking: 22 digits, "9400 1" then the serial, then a mod-10 check digit.
            body = f"94001{self.random_int(min=0, max=9_999_999_999_999_999):016d}"
            return f"{body}{mod10_check_digit(body)}"
        if carrier in self.s10_country_codes:
            return self._s10_tracking_number(self.s10_country_codes[carrier])
        if carrier == "DHL":
            return str(self.random_int(min=1000000000, max=9999999999))
        alpha = "".join(self.random_uppercase_letter() for _ in range(4))
        return f"{alpha}{self.random_int(min=1000000000, max=9999999999)}"

    def _s10_tracking_number(self, country_code: str) -> str:
        """A UPU S10 identifier: service indicator, eight-digit serial, check digit, ISO country code."""
        service = self.random_element(S10_SERVICE_LETTERS) + self.random_uppercase_letter()
        serial = f"{self.random_int(min=0, max=99_999_999):08d}"
        return f"{service}{serial}{s10_check_digit(serial)}{country_code}"

    def coupon_code(self) -> str:
        prefix = self.random_element(self.coupon_prefixes)
        suffix = str(self.random_int(min=10, max=99))
        return f"{prefix}{suffix}"

    def price(self, min_dollars: int = 1, max_dollars: int = 999) -> str:
        dollars = self.random_int(min=min_dollars, max=max_dollars)
        cents = self.random_int(min=0, max=99)
        return f"${dollars}.{cents:02d}"

    def discount_percentage(self) -> str:
        return f"{self.random_int(min=5, max=75)}%"

    def review_rating(self) -> int:
        return self.random_int(min=1, max=5)

    def full_order(self) -> dict[str, str | int]:
        carrier = self.shipping_carrier()
        return {
            "order_id": self.order_id(),
            "product": self.product_name(include_brand=True),
            "sku": self.sku(),
            "price": self.price(),
            "payment_method": self.payment_method(),
            "customer_type": self.customer_type(),
            "status": self.order_status(),
            "carrier": carrier,
            "tracking_number": self.tracking_number(carrier=carrier),
            "review_rating": self.review_rating(),
        }
