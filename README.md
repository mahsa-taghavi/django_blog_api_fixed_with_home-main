# django_blog_api_fixed_with_home-main
# 📝 Django Blog API (DRF)

A minimal yet powerful **Blog REST API** built with Django & Django REST Framework (DRF).

## 🚀 Features
- 🔐 User registration & token authentication  
- 📰 Posts (create, read, update, delete)  
- 💬 Comments  
- ❤️ Likes (one like per user per post)  
- 🏷️ Categories & Tags  

---

## ⚙️ Quick Start (Local Setup)

```bash
# 1️⃣ Create and activate virtual environment
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate

# 2️⃣ Install dependencies
pip install -r requirements.txt

# 3️⃣ Apply migrations and run the development server
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver


🔑 Environment Variables
This project uses environment variables for configuration.
Create a .env file in the root directory based on .env.example:
DJANGO_SECRET_KEY=your-secret-key
DJANGO_DEBUG=True
# DATABASE_URL=postgres://username:password@localhost:5432/dbname



🧩 API Endpoints
POST   /api/auth/register/         # Register new user
POST   /api/auth/login/            # Obtain auth token (username & password)
GET    /api/posts/                 # List posts
POST   /api/posts/                 # Create post
GET    /api/posts/{id}/            # Retrieve post
PUT    /api/posts/{id}/            # Update post
DELETE /api/posts/{id}/            # Delete post
GET    /api/posts/{id}/comments/   # List comments
POST   /api/posts/{id}/comments/   # Add comment
POST   /api/posts/{id}/like/       # Like or unlike a post


🧪 API Testing (Postman / Thunder Client)
We’ve included a Postman collection to easily test all API endpoints.
1.Open api_tests/blog_api_collection.json in Postman or Thunder Client.
2.Register a new user.
3.Login to get an auth_token.
4.Use that token for authenticated requests (create posts, like, comment, etc.).

🛠️ Tech Stack
.Python 3.12+
.Django
.Django REST Framework
.SQLite (default database)

📄 License & Notes
This project is intentionally minimal for educational and portfolio use.
Feel free to fork, modify, and experiment!

