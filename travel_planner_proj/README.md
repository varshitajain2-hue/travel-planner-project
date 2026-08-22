# ✈️ Travel Planner — Django 5 Web Application

A full-featured, production-ready travel planning platform built with **Django 5**, **Bootstrap 5**,
**SQLite**, and **Chart.js**. Plan trips, build day-by-day itineraries, book hotels, track expenses
against a budget, manage packing checklists, write travel notes, favorite destinations, and leave
reviews — all from one polished, responsive interface.

---

## ✨ Features

| Module | Description |
|---|---|
| **Accounts** | Registration, login/logout, password reset/change, extended user profiles with avatar upload |
| **Destinations** | Browse/search/filter destinations by category, budget level, keyword; full CRUD for staff/creators |
| **Trips** | Personal trip planner with statuses (planning, booked, ongoing, completed, cancelled) |
| **Itinerary** | Day-by-day itinerary builder with scheduled activities, times, locations, and costs |
| **Hotels** | Hotel catalog with search/filter by destination, star rating, price |
| **Bookings** | Hotel booking system linked to trips, with automatic price calculation and cancellation |
| **Expenses** | Expense tracker per trip with categories, receipts, and running totals |
| **Budget Planner** | Category-based budget planning compared against actual spend, with progress bars |
| **Packing Checklist** | Per-trip packing lists with categories, essentials flagging, and AJAX check-off |
| **Travel Notes** | Free-form journal/notes per trip, with pinning |
| **Reviews & Ratings** | 5-star reviews per destination (one per user) |
| **Favorites** | Bookmark destinations for quick access |
| **Dashboard** | Personal analytics dashboard with Chart.js visualizations (spend by category, budget vs. actual, trip status breakdown) |
| **Admin Panel** | Fully customized Django Admin for managing every model, with inlines, filters, and search |
| **Search & Filters** | Implemented across Destinations, Hotels |
| **Pagination** | Implemented across all list views |
| **Image Uploads** | Avatars, destination photos, hotel photos, trip covers, expense receipts |

---

## 🗂️ Project Structure

```
travel_planner_proj/
├── manage.py
├── requirements.txt
├── README.md
├── travel_planner/          # Project settings, root URLs, WSGI/ASGI
├── accounts/                 # Auth + user profiles
├── destinations/              # Destination catalog + categories
├── trips/                     # Trips + itinerary (days & activities)
├── hotels/                    # Hotels + bookings
├── expenses/                  # Expenses + budget planner
├── packing/                   # Packing checklists
├── notes/                     # Travel notes
├── reviews/                   # Reviews + favorites
├── dashboard/                 # Analytics dashboard (Chart.js)
├── templates/                 # Shared base template, partials, home page
├── static/                    # CSS, JS, images
└── media/                     # User-uploaded files (created at runtime)
```

Each Django app follows the standard convention: `models.py`, `forms.py`, `views.py`, `urls.py`,
`admin.py`, and an app-namespaced `templates/<app_name>/` directory.

---

## 🚀 Getting Started

### 1. Clone / extract the project and create a virtual environment

```bash
cd travel_planner_proj
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Apply database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. (Optional but recommended) Seed sample data

Populates categories, 10 destinations, hotels, a demo trip with itinerary/expenses/budget/packing/notes,
reviews, favorites, and two users:

```bash
python manage.py seed_data
```

This creates:
- **Superuser:** `admin` / `admin12345`
- **Demo user:** `traveler` / `traveler12345`

### 5. Create your own superuser (if you skipped seeding)

```bash
python manage.py createsuperuser
```

### 6. Run the development server

```bash
python manage.py runserver
```

Visit **http://127.0.0.1:8000/** for the app and **http://127.0.0.1:8000/admin/** for the admin panel.

---

## 🧱 Tech Stack

- **Backend:** Django 5.0 (class-based + function-based views, model forms, signals)
- **Database:** SQLite (swap `DATABASES` in `settings.py` for PostgreSQL/MySQL in production)
- **Frontend:** Bootstrap 5.3, Bootstrap Icons, vanilla JavaScript
- **Charts:** Chart.js 4 (doughnut, pie, and bar charts fed by JSON from Django views)
- **Images:** Pillow, `ImageField` with `MEDIA_ROOT` served in development

---

## 🔐 Key Design Notes

- **Authentication & permissions:** Trip/expense/packing/note data is always scoped to
  `request.user`; destination/hotel edits require staff or ownership via `UserPassesTestMixin`.
- **Auto profile creation:** A `post_save` signal on `User` guarantees every account has a
  `UserProfile` — no manual step required.
- **Derived financial fields:** `Trip.total_spent`, `Trip.budget_remaining`, and
  `Budget.percent_used` are computed properties, always reflecting live `Expense` data.
- **Booking price calculation:** `Booking.save()` automatically computes `total_price` from
  nights × rooms × the hotel's nightly rate.
- **Validation:** Model-level `clean()` methods (trip/booking date ordering) plus form-level
  validation (ratings 1–5, positive amounts, required destination) protect data integrity.
- **Reusable pagination partial:** `templates/partials/pagination.html` works with any
  Django `ListView` supplying `page_obj`, preserving existing query-string filters.

---

## 📊 Sample Data / Fixtures

Run `python manage.py seed_data --flush` to wipe and re-seed sample content at any time.

---

## 🛠️ Extending the Project

- Swap SQLite for PostgreSQL by updating `DATABASES` in `travel_planner/settings.py`.
- Add REST API support with Django REST Framework by wrapping existing models/serializers.
- Add real email delivery for password resets by configuring `EMAIL_BACKEND` in production
  (defaults to console backend during development).
- Deploy behind Gunicorn + Nginx; run `python manage.py collectstatic` before deployment.

---

## 📄 License

This project is provided as a learning/starter template — use and modify freely.
