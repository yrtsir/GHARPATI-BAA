import random
from io import BytesIO

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User

from rental.models import Profile, Area, House

try:
    import requests
except ImportError:
    requests = None

from PIL import Image, ImageDraw


AREA_NAMES = ["Kathmandu", "Lalitpur", "Bhaktapur", "Pokhara", "Biratnagar", "Chitwan"]

HOUSES = [
    dict(title="Modern 2BHK Apartment in Baneshwor", area="Kathmandu", address="Baneshwor, Kathmandu",
         house_type="apartment", price=22000, bedrooms=2, bathrooms=1, parking=True, furnished=True, pet_friendly=False,
         description="A bright, modern apartment close to New Baneshwor's main road, perfect for working professionals. Walking distance to bus stops, supermarkets and cafes."),
    dict(title="Cozy Room near Patan Durbar Square", area="Lalitpur", address="Mangal Bazar, Lalitpur",
         house_type="room", price=9000, bedrooms=1, bathrooms=1, parking=False, furnished=False, pet_friendly=False,
         description="A quiet single room in the heart of Patan's old town, steps away from Patan Durbar Square. Ideal for students or solo tenants."),
    dict(title="Spacious Family House in Bhaktapur", area="Bhaktapur", address="Suryabinayak, Bhaktapur",
         house_type="house", price=45000, bedrooms=4, bathrooms=3, parking=True, furnished=False, pet_friendly=True,
         description="A large independent house with a private garden and parking, well suited for a family. Pets welcome."),
    dict(title="Lakeview Villa in Pokhara", area="Pokhara", address="Lakeside, Pokhara",
         house_type="villa", price=60000, bedrooms=3, bathrooms=2, parking=True, furnished=True, pet_friendly=True,
         description="A fully furnished villa with partial views of Phewa Lake. Minutes from Lakeside's restaurants and boating docks."),
    dict(title="Budget Flat in Koteshwor", area="Kathmandu", address="Koteshwor, Kathmandu",
         house_type="flat", price=15000, bedrooms=2, bathrooms=1, parking=False, furnished=False, pet_friendly=False,
         description="An affordable flat on the Ring Road, close to public transport and the Koteshwor market area."),
    dict(title="Furnished Studio in Jhamsikhel", area="Lalitpur", address="Jhamsikhel, Lalitpur",
         house_type="room", price=18000, bedrooms=1, bathrooms=1, parking=False, furnished=True, pet_friendly=False,
         description="A stylish, fully furnished studio in trendy Jhamsikhel, surrounded by cafes and boutique stores."),
    dict(title="Riverside House in Chitwan", area="Chitwan", address="Bharatpur, Chitwan",
         house_type="house", price=30000, bedrooms=3, bathrooms=2, parking=True, furnished=False, pet_friendly=True,
         description="A peaceful house near the riverbanks of Bharatpur, with plenty of outdoor space and a secure compound."),
    dict(title="Business District Apartment in Biratnagar", area="Biratnagar", address="Main Road, Biratnagar",
         house_type="apartment", price=20000, bedrooms=2, bathrooms=2, parking=True, furnished=False, pet_friendly=False,
         description="A well-located apartment near Biratnagar's commercial district, ideal for professionals working nearby."),
    dict(title="Traditional Newari House in Bhaktapur", area="Bhaktapur", address="Taumadhi Square, Bhaktapur",
         house_type="house", price=35000, bedrooms=3, bathrooms=2, parking=False, furnished=False, pet_friendly=True,
         description="A charming traditional Newari-style home near Taumadhi Square, full of character and history."),
    dict(title="Hillside Cottage in Pokhara", area="Pokhara", address="Sarangkot Road, Pokhara",
         house_type="room", price=12000, bedrooms=1, bathrooms=1, parking=False, furnished=True, pet_friendly=False,
         description="A small furnished cottage on the way to Sarangkot, with fresh air and mountain views."),
    dict(title="Premium 3BHK in Baluwatar", area="Kathmandu", address="Baluwatar, Kathmandu",
         house_type="apartment", price=55000, bedrooms=3, bathrooms=2, parking=True, furnished=True, pet_friendly=False,
         description="An upscale, fully furnished apartment in the diplomatic area of Baluwatar, with 24-hour security."),
    dict(title="Compact Room for Students in Kirtipur", area="Kathmandu", address="Kirtipur, Kathmandu",
         house_type="room", price=7000, bedrooms=1, bathrooms=1, parking=False, furnished=False, pet_friendly=False,
         description="An affordable room close to Tribhuvan University, ideal for students on a budget."),
]


class Command(BaseCommand):
    help = "Seeds the database with a demo owner and realistic sample houses."

    def fetch_image(self, seed_id, width=900, height=600):
        if requests:
            try:
                url = f"https://picsum.photos/seed/gharpatti{seed_id}/{width}/{height}"
                resp = requests.get(url, timeout=8)
                if resp.status_code == 200:
                    return ContentFile(resp.content, name=f"house_{seed_id}.jpg")
            except Exception:
                pass

        # Fallback: generate a simple branded placeholder locally, no internet needed
        img = Image.new("RGB", (width, height), color=(20, 51, 44))
        draw = ImageDraw.Draw(img)
        draw.text((width / 2 - 100, height / 2 - 10), "GHARPATTI BAA", fill=(201, 162, 75))
        buffer = BytesIO()
        img.save(buffer, format="JPEG")
        return ContentFile(buffer.getvalue(), name=f"house_{seed_id}.jpg")

    def handle(self, *args, **options):
        # 1. Ensure areas exist
        areas = {}
        for name in AREA_NAMES:
            area, _ = Area.objects.get_or_create(name=name)
            areas[name] = area
        self.stdout.write(self.style.SUCCESS(f"Areas ready: {', '.join(AREA_NAMES)}"))

        # 2. Ensure a demo owner account exists
        owner, created = User.objects.get_or_create(
            username="demo_owner",
            defaults={"email": "demo_owner@gharpattibaa.com"},
        )
        if created:
            owner.set_password("DemoOwner123!")
            owner.save()
            Profile.objects.get_or_create(user=owner, defaults={"role": "owner", "phone": "9800000000"})
            self.stdout.write(self.style.SUCCESS("Created demo owner account: demo_owner / DemoOwner123!"))
        else:
            Profile.objects.get_or_create(user=owner, defaults={"role": "owner"})
            self.stdout.write("Demo owner account already exists — reusing it.")

        # 3. Create houses (skip any that already exist by title, so this is safe to re-run)
        created_count = 0
        for i, data in enumerate(HOUSES, start=1):
            if House.objects.filter(title=data["title"]).exists():
                continue

            house = House(
                owner=owner,
                title=data["title"],
                description=data["description"],
                price=data["price"],
                area=areas[data["area"]],
                address=data["address"],
                house_type=data["house_type"],
                bedrooms=data["bedrooms"],
                bathrooms=data["bathrooms"],
                parking=data["parking"],
                furnished=data["furnished"],
                pet_friendly=data["pet_friendly"],
                status="available",
            )
            house.image.save(f"house_{i}.jpg", self.fetch_image(i), save=False)
            house.save()
            created_count += 1
            self.stdout.write(f"  + {data['title']}")

        self.stdout.write(self.style.SUCCESS(f"\nDone. {created_count} new house(s) added."))