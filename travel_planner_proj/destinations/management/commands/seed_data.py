"""
Management command that populates the database with realistic sample data
so the app can be explored immediately after installation.

Usage:
    python manage.py seed_data
"""
import random
from datetime import date, timedelta

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from destinations.models import Category, Destination
from expenses.models import ExpenseCategory, Expense, Budget
from hotels.models import Hotel, Booking
from notes.models import TravelNote
from packing.models import PackingItem
from reviews.models import Review, Favorite
from trips.models import Trip, ItineraryDay, ItineraryActivity


class Command(BaseCommand):
    help = 'Seed the database with sample destinations, hotels, users, and trips.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--flush', action='store_true',
            help='Delete existing sample data before seeding.',
        )

    def handle(self, *args, **options):
        if options['flush']:
            self.stdout.write('Flushing existing data...')
            for model in [Booking, Hotel, Expense, Budget, ExpenseCategory,
                          PackingItem, TravelNote, ItineraryActivity, ItineraryDay,
                          Trip, Review, Favorite, Destination, Category]:
                model.objects.all().delete()

        self.stdout.write('Creating categories...')
        categories = {}
        for name, icon in [
            ('Beach', 'bi-umbrella-fill'), ('Mountain', 'bi-triangle-fill'),
            ('City', 'bi-building'), ('Adventure', 'bi-compass'),
            ('Cultural', 'bi-bank'), ('Wildlife', 'bi-tree-fill'),
        ]:
            categories[name], _ = Category.objects.get_or_create(name=name, defaults={'icon': icon})

        self.stdout.write('Creating users...')
        admin_user, created = User.objects.get_or_create(
            username='admin', defaults={'email': 'admin@travelplanner.com', 'is_staff': True, 'is_superuser': True}
        )
        if created:
            admin_user.set_password('admin12345')
            admin_user.save()
            self.stdout.write(self.style.SUCCESS('  Created superuser "admin" / password "admin12345"'))

        demo_user, created = User.objects.get_or_create(
            username='traveler', defaults={'email': 'traveler@example.com', 'first_name': 'Alex', 'last_name': 'Rivera'}
        )
        if created:
            demo_user.set_password('traveler12345')
            demo_user.save()
            demo_user.profile.bio = 'Passionate traveler exploring one country at a time. Coffee addict, mountain lover.'
            demo_user.profile.country = 'United States'
            demo_user.profile.travel_style = 'backpacker'
            demo_user.profile.save()
            self.stdout.write(self.style.SUCCESS('  Created demo user "traveler" / password "traveler12345"'))

        self.stdout.write('Creating destinations...')
        destination_data = [
            ('Santorini', 'Santorini', 'Greece', 'Beach', 220,
             'Iconic white-washed buildings, blue-domed churches, and unforgettable sunsets over the caldera.', 'destinations/santorini.jpg'),
            ('Kyoto', 'Kyoto', 'Japan', 'Cultural', 150,
             'Ancient temples, bamboo groves, and traditional geisha districts blend seamlessly with modern life.', 'destinations/kyoto.jpg'),
            ('Swiss Alps', 'Zermatt', 'Switzerland', 'Mountain', 280,
             'Breathtaking alpine peaks, world-class skiing, and the iconic Matterhorn towering above charming villages.', 'destinations/swiss-alps.jpg'),
            ('Bali', 'Ubud', 'Indonesia', 'Beach', 90,
             'Lush rice terraces, spiritual temples, and pristine beaches make Bali a paradise for every traveler.', 'destinations/bali.jpg'),
            ('New York City', 'New York', 'USA', 'City', 300,
             'The city that never sleeps offers iconic skylines, Broadway shows, and world-class cuisine.', 'destinations/new-york-city.jpg'),
            ('Serengeti', 'Serengeti', 'Tanzania', 'Wildlife', 350,
             'Witness the Great Migration and spot the Big Five on an unforgettable African safari.', 'destinations/serengeti.jpg'),
            ('Machu Picchu', 'Cusco', 'Peru', 'Adventure', 130,
             'Trek the Inca Trail to reach this awe-inspiring 15th-century citadel set high in the Andes mountains.', 'destinations/machu-picchu.jpg'),
            ('Barcelona', 'Barcelona', 'Spain', 'City', 160,
             "Gaudi's fantastical architecture meets Mediterranean beaches and vibrant tapas culture.", 'destinations/barcelona.jpg'),
            ('Queenstown', 'Queenstown', 'New Zealand', 'Adventure', 200,
             'The adventure capital of the world: bungee jumping, jet boating, and stunning fjords await.', 'destinations/queenstown.jpg'),
            ('Marrakech', 'Marrakech', 'Morocco', 'Cultural', 100,
             'Vibrant souks, ornate palaces, and the buzzing energy of Jemaa el-Fnaa square.', 'destinations/marrakech.jpg'),
            ('Paris', 'Paris', 'France', 'City', 240,
             'Romantic boulevards, world-famous art, and café-lined streets make every stroll feel cinematic.', 'destinations/paris.jpg'),
            ('Dubai', 'Dubai', 'United Arab Emirates', 'City', 260,
             'Soaring architecture, desert adventures, and vibrant waterfront districts blend tradition with bold modernity.', 'destinations/dubai.jpg'),
            ('Iceland', 'Reykjavík', 'Iceland', 'Adventure', 220,
             'Chase northern lights, explore dramatic waterfalls, and soak in geothermal landscapes unlike anywhere else.', 'destinations/iceland.jpg'),
            ('Amalfi Coast', 'Positano', 'Italy', 'Beach', 210,
             'Pastel cliffside villages, sparkling Tyrrhenian waters, and winding coastal roads create an iconic Italian escape.', 'destinations/amalfi-coast.jpg'),
            ('Cape Town', 'Cape Town', 'South Africa', 'Wildlife', 120,
             'Table Mountain, nearby vineyards, and spectacular ocean drives make this a city of unforgettable contrasts.', 'destinations/cape-town.jpg'),
            ('Banff', 'Banff', 'Canada', 'Mountain', 190,
             'Turquoise glacial lakes, jagged peaks, and wildlife-filled trails offer a pristine Rocky Mountain adventure.', 'destinations/banff.jpg'),
            ('Lisbon', 'Lisbon', 'Portugal', 'City', 110,
             'Golden trams, tiled facades, and panoramic hilltop viewpoints set the pace for a relaxed city break.', 'destinations/lisbon.jpg'),
            ('Petra', 'Wadi Musa', 'Jordan', 'Cultural', 180,
             'Walk through the rose-red Siq to discover an ancient city carved directly into sandstone cliffs.', 'destinations/petra.jpg'),
            ('Maldives', 'Male', 'Maldives', 'Beach', 450,
             'Crystal-clear lagoons, overwater villas, and vibrant coral reefs make this the ultimate island escape.', 'destinations/maldives.jpg'),
            ('Prague', 'Prague', 'Czech Republic', 'City', 140,
             'Gothic towers, cobbled lanes, and a storybook old town invite unhurried exploration in every season.', 'destinations/prague.jpg'),
            ('Patagonia', 'El Chalten', 'Argentina', 'Adventure', 170,
             'Dramatic granite peaks, blue glaciers, and wide-open trails reward travelers with unforgettable views.', 'destinations/patagonia.jpg'),
            ('Singapore', 'Singapore', 'Singapore', 'City', 230,
             'Lush gardens, remarkable skyline views, and acclaimed food markets meet in this energetic island city.', 'destinations/singapore.jpg'),
        ]
        destinations = []
        for name, city, country, cat, cost, desc, image_path in destination_data:
            dest, _ = Destination.objects.get_or_create(
                name=name, city=city,
                defaults={
                    'country': country, 'category': categories[cat],
                    'description': desc, 'image': image_path, 'average_cost_per_day': cost,
                    'budget_level': random.choice(['$', '$$', '$$$', '$$$$']),
                    'best_season': random.choice(['Apr - Jun', 'Sep - Nov', 'Dec - Feb', 'Year-round']),
                    'is_featured': random.choice([True, True, False]),
                    'created_by': admin_user,
                }
            )
            fields_to_update = []
            if not dest.image:
                dest.image = image_path
                fields_to_update.append('image')
            if not dest.average_cost_per_day:
                dest.average_cost_per_day = cost
                fields_to_update.append('average_cost_per_day')
            if fields_to_update:
                dest.save(update_fields=fields_to_update)
            destinations.append(dest)

        self.stdout.write('Creating hotels...')
        hotel_names = ['Grand Plaza', 'Sunset Resort', 'Harbor View Inn', 'The Royal Stay', 'Cozy Corner Lodge']
        for dest in destinations:
            for i in range(2):
                Hotel.objects.get_or_create(
                    name=f'{random.choice(hotel_names)} {dest.city}',
                    destination=dest,
                    defaults={
                        'address': f'{random.randint(1,200)} Main Street, {dest.city}',
                        'description': f'A comfortable stay near the heart of {dest.city}, perfect for exploring {dest.name}.',
                        'star_rating': random.randint(2, 5),
                        'price_per_night': random.randint(60, 450),
                        'amenities': 'WiFi, Breakfast, Pool, Air Conditioning, Parking',
                        'total_rooms': random.randint(10, 80),
                        'contact_email': 'reservations@example.com',
                        'contact_phone': '+1-555-0100',
                    }
                )

        self.stdout.write('Creating expense categories...')
        expense_cats = {}
        for name, icon, color in [
            ('Accommodation', 'bi-building', '#0d6efd'), ('Food & Dining', 'bi-cup-hot', '#fd7e14'),
            ('Transport', 'bi-airplane', '#198754'), ('Activities', 'bi-camera', '#6f42c1'),
            ('Shopping', 'bi-bag', '#d63384'), ('Miscellaneous', 'bi-three-dots', '#6c757d'),
        ]:
            expense_cats[name], _ = ExpenseCategory.objects.get_or_create(
                name=name, defaults={'icon': icon, 'color': color})

        self.stdout.write('Creating a sample trip for the demo user...')
        start = date.today() + timedelta(days=20)
        trip, created = Trip.objects.get_or_create(
            user=demo_user, title='Greek Island Adventure',
            defaults={
                'destination': destinations[0], 'start_date': start, 'end_date': start + timedelta(days=6),
                'status': 'planning', 'total_budget': 2500, 'notes': 'Bucket list trip to the Greek islands!',
            }
        )
        if created:
            for i in range(3):
                day = ItineraryDay.objects.create(trip=trip, date=start + timedelta(days=i),
                                                    title=['Arrival & Exploration', 'Caldera Tour', 'Beach Day'][i])
                ItineraryActivity.objects.create(
                    day=day, time='09:00', title=['Airport Transfer', 'Boat Tour', 'Red Beach Visit'][i],
                    activity_type=['transport', 'activity', 'sightseeing'][i],
                    location='Santorini', estimated_cost=[40, 90, 15][i],
                )
            for cat_name, amt in [('Accommodation', 900), ('Food & Dining', 45), ('Activities', 90)]:
                Expense.objects.create(trip=trip, user=demo_user, category=expense_cats[cat_name],
                                        title=f'{cat_name} expense', amount=amt, date=start)
            for cat_name, planned in [('Accommodation', 1000), ('Food & Dining', 500),
                                       ('Transport', 400), ('Activities', 400), ('Shopping', 200)]:
                Budget.objects.create(trip=trip, category=expense_cats[cat_name], planned_amount=planned)
            for item_name, cat in [('Passport', 'documents'), ('Sunscreen', 'toiletries'),
                                    ('Swimsuit', 'clothing'), ('Camera', 'electronics'), ('Phone Charger', 'electronics')]:
                PackingItem.objects.create(trip=trip, name=item_name, category=cat,
                                            is_essential=(cat == 'documents'), is_packed=random.choice([True, False]))
            TravelNote.objects.create(trip=trip, title='Restaurant Recommendations',
                                       content='Try the seafood at the harbor - locals say it is the freshest catch in town.',
                                       is_pinned=True)
            hotel = trip.destination.hotels.first()
            if hotel:
                Booking.objects.create(user=demo_user, hotel=hotel, trip=trip,
                                        check_in=start, check_out=start + timedelta(days=6),
                                        guests=2, rooms=1, status='confirmed')

        self.stdout.write('Creating sample reviews and favorites...')
        reviewers = [demo_user]
        for username, first_name in [('wanderlust_amy', 'Amy'), ('roam_with_jay', 'Jay')]:
            reviewer, created = User.objects.get_or_create(username=username, defaults={'first_name': first_name})
            if created:
                reviewer.set_password('traveler12345')
                reviewer.save()
            reviewers.append(reviewer)

        review_copy = [
            ('A memorable trip', 'Beautiful, well worth the visit, and easy to fill with special moments.'),
            ('Would happily return', 'A great mix of atmosphere, attractions, and memorable local experiences.'),
            ('Excellent destination', 'Everything felt thoughtfully paced, scenic, and rewarding to explore.'),
        ]
        for index, dest in enumerate(destinations):
            for reviewer_index, reviewer in enumerate(reviewers):
                title, comment = review_copy[reviewer_index]
                Review.objects.update_or_create(
                    destination=dest, user=reviewer,
                    defaults={
                        'rating': [5, 4, 5][(index + reviewer_index) % 3],
                        'title': title,
                        'comment': f'{dest.name}: {comment}',
                    }
                )
            Favorite.objects.get_or_create(user=demo_user, destination=dest)

        self.stdout.write(self.style.SUCCESS('✔ Sample data seeded successfully!'))
        self.stdout.write('  Login as: admin / admin12345 (superuser)')
        self.stdout.write('  Login as: traveler / traveler12345 (demo user with sample trip)')
