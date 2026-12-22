# coderr Backend

coderr Backend is a Django REST API for a freelance marketplace. Business users publish offers with three pricing tiers, customers place orders based on these offers and leave reviews for business users. It provides token-based authentication, user profiles, offers with offer details, orders, reviews, and platform statistics. The API uses SQLite for local data storage and Django REST Framework for serialization, permissions, and authentication. The frontend for this project can be found here: `https://github.com/Developer-Akademie-Backendkurs/project.Coderr`

## Quickstart

### Prerequisites

* Python 3
* pip

### Setup

Windows:

```
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.template .env
python manage.py migrate
```

MacOS/Linux:

```
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.template .env
python manage.py migrate
```

Set `SECRET_KEY` in `.env` to a Django secret key.

```
python manage.py runserver
```

The API is available at `http://127.0.0.1:8000/api/`.

## Usage

Authentication endpoints:

* `POST /api/registration/`
* `POST /api/login/`

Profile endpoints:

* `GET /api/profile/<user_id>/`
* `PATCH /api/profile/<user_id>/`
* `GET /api/profiles/business/`
* `GET /api/profiles/customer/`

Offer endpoints:

* `GET /api/offers/`
* `POST /api/offers/`
* `GET /api/offers/<offer_id>/`
* `PATCH /api/offers/<offer_id>/`
* `DELETE /api/offers/<offer_id>/`
* `GET /api/offerdetails/<detail_id>/`

The offer list supports the query parameters `creator_id`, `min_price`, `max_delivery_time`, `ordering`, `search`, and `page_size`.

Order endpoints:

* `GET /api/orders/`
* `POST /api/orders/`
* `PATCH /api/orders/<order_id>/`
* `GET /api/order-count/<business_user_id>/`
* `GET /api/completed-order-count/<business_user_id>/`

Review endpoints:

* `GET /api/reviews/`
* `POST /api/reviews/`
* `PATCH /api/reviews/<review_id>/`
* `DELETE /api/reviews/<review_id>/`

Platform statistics:

* `GET /api/base-info/`

Protected endpoints require a token:

```
Authorization: Token <token>
```

To use the Django admin at `/admin/`, create a superuser first:

```
python manage.py createsuperuser
```

## Notes

* The project uses SQLite through `db.sqlite3`.
* Authentication is provided through Django REST Framework Token Authentication.
* Users are either of type `customer` or `business`. Only business users can create offers and update order statuses, only customers can create orders and reviews.
* An offer always consists of exactly three details of the types `basic`, `standard`, and `premium`.
* A customer can review each business user only once.
* Uploaded files such as profile pictures and offer images are stored in the media directory.