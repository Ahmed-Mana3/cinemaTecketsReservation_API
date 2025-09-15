Cinema Teclets Reservation API (for educational purpose)
📌 Introduction

This project is a Django REST Framework (DRF) demo that showcases multiple approaches to building REST APIs in Django. It includes examples using:

Pure Django JSON responses (no REST framework)

Function-Based Views (FBVs)

Class-Based Views (CBVs)

Mixins

Generics

ViewSets
Additionally, it demonstrates business logic endpoints for movies and reservations, as well as custom permissions for post authors.


🚀 Usage

Once the server is running, visit:

http://127.0.0.1:8000/ for the project root.

API endpoints are available under configured URLs (e.g., /api/guests/, /api/movies/, etc.).

.

📡 API Endpoints
🔹 1. Without REST Framework

GET /django/no_rest_no_model → Returns hardcoded guest list.

GET /django/no_rest_from_model → Returns guests from database.

🔹 2. Function-Based Views (FBVs)

GET/POST /rest/FBV_list → List or create guests.

GET/PUT/DELETE /rest/FBV_pk/<int:pk> → Retrieve, update, or delete guest.

🔹 3. Class-Based Views (CBVs)

GET/POST /rest/CBV_list → List or create guests.

GET/PUT/DELETE /rest/CBV_pk/<int:pk> → Guest detail operations.

🔹 4. Mixins

GET/POST /rest/mixins_list → List or create guests.

GET/PUT/DELETE /rest/mixins_pk/<int:pk> → Guest detail operations.

🔹 5. Generics

GET/POST /rest/generics_list → List or create guests (Token Auth enabled).

GET/PUT/DELETE /rest/generics_pk/<int:pk> → Guest detail operations.

🔹 6. ViewSets (Router)

/rest/viewsets/guests/

/rest/viewsets/movies/

/rest/viewsets/reservations/

🔹 7. Business Logic

GET /rest/find_movie/ → Find a movie by hall & name.

POST /rest/new_reservation/ → Create a reservation for a movie & guest.

🔹 8. Posts (with custom permissions)

GET/PUT /rest/Post_pk/<int:pk> → Retrieve or update post (only author can update).

🔹 9. Authentication

POST /api-token-auth/ → Obtain an authentication token.

✨ Features

Multiple API implementation styles (FBV, CBV, Mixins, Generics, ViewSets).

Token Authentication for secure endpoints.

Role-based permissions (IsAuthorOrReadOnly).

Business logic APIs for movies & reservations.

Fully browsable DRF API interface.


🧪 Examples
Example: Create Guest
POST /rest/FBV_list
Content-Type: application/json

{
  "name": "John Doe",
  "phone": "123456789"
}

Example: Find Movie
GET /rest/find_movie/
Content-Type: application/json

{
  "hall": "A",
  "name": "Inception"
}

Example: Token Authentication
POST /api-token-auth/
Content-Type: application/json

{
  "username": "admin",
  "password": "adminpassword"
}
