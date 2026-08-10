# 🏠 GHARPATTI BAA

### House Rental Management System

**GHARPATTI BAA** is a Django-based house rental management platform designed to make finding, listing, and managing rental properties easier.

The system provides separate workflows for **tenants, property owners, and administrators**, allowing users to browse properties, submit rental requests, manage houses, and handle rental operations through a centralized platform.

---

## ✨ Features

### 👤 Tenant

* User registration and login
* Browse available rental properties
* Search and explore houses
* View detailed property information
* Submit rental requests
* Track rental request status
* Manage user profile
* Logout securely

### 🏠 Property Owner

* Owner dashboard
* Add new rental properties
* Edit property information
* Delete properties
* View owned properties
* Manage rental requests
* Accept or reject rental requests
* Manage property information and availability

### 🛡️ Administrator

* Manage users
* Manage rental properties
* Manage areas
* Manage rental requests
* Manage bookings
* Manage property images
* Access Django administration panel

### 🖼️ Property Management

Each property can contain information such as:

* Property title
* Property type
* Description
* Rental price
* Location/area
* Address
* Number of bedrooms
* Number of bathrooms
* Parking availability
* Furnished status
* Pet-friendly status
* Property image
* Additional gallery images

---

## 🛠️ Technologies Used

| Technology | Purpose                   |
| ---------- | ------------------------- |
| Python     | Backend programming       |
| Django     | Web framework             |
| SQLite     | Database                  |
| HTML5      | Page structure            |
| CSS3       | Styling                   |
| JavaScript | Client-side functionality |
| Bootstrap  | Responsive UI             |
| Git        | Version control           |
| GitHub     | Source-code management    |

---

## 🏗️ Project Structure

```text
GHARPATTI_BAA/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── rental/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── admin.py
│   └── migrations/
│
├── templates/
│   ├── accounts/
│   ├── houses/
│   ├── components/
│   ├── base.html
│   └── home.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── main.js
│   └── images/
│
├── media/
│   └── houses/
│
├── db.sqlite3
├── manage.py
└── README.md
```

---

## 🗄️ Main Database Models

### House

Stores rental property information including:

* Title
* Description
* Price
* Area
* Address
* House type
* Bedrooms
* Bathrooms
* Property status
* Owner
* Main image

### Area

Stores property locations used for organizing and filtering houses.

### Profile

Stores additional information associated with registered users.

### RentalRequest

Handles requests made by tenants to rent properties.

### Favorite

Allows users to save properties they are interested in.

### Booking

Stores rental/booking information.

### HouseImage

Stores additional property gallery images associated with a house.

### ContactMessage

Stores messages submitted through the contact system.

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yrtsir/GHARPATI-BAAA.git
cd GHARPATI-BAAA
```

### 2. Create a virtual environment

Windows:

```powershell
python -m venv venv
```

### 3. Activate the virtual environment

PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

Git Bash:

```bash
source venv/Scripts/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Create an administrator account

```bash
python manage.py createsuperuser
```

Follow the prompts to create the admin account.

### 7. Start the development server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

---

## 🔐 User Roles

The application is designed around three main roles:

```text
                    GHARPATTI BAA
                          │
          ┌───────────────┼───────────────┐
          │               │               │
       TENANT           OWNER           ADMIN
          │               │               │
      Find House      Add House       Manage System
      View Details    Edit House      Manage Users
      Send Request   Requests        Manage Houses
      Track Request  Approve/Reject   Manage Data
```

---

## 🔄 Rental Request Workflow

```text
Tenant
   │
   ▼
Browse Houses
   │
   ▼
View House Details
   │
   ▼
Send Rental Request
   │
   ▼
Owner Receives Request
   │
   ├───────────────┐
   │               │
   ▼               ▼
Accept           Reject
   │               │
   ▼               ▼
Request          Request
Approved         Rejected
```

---

## 🧪 Testing

The system has been tested for:

* User registration
* User login/logout
* House listing
* House detail pages
* Owner dashboard
* My Houses
* Rental request submission
* Owner request management
* About page
* Contact page
* Django system checks
* Media configuration
* Database operations

Django system validation:

```bash
python manage.py check
```

Expected result:

```text
System check identified no issues (0 silenced).
```

---

## 📱 Responsive Design

The interface is designed to work across:

* Desktop
* Laptop
* Tablet
* Mobile devices

The frontend uses a responsive layout with reusable components and a centralized stylesheet.

---

## 🔒 Security

The application uses Django's built-in security mechanisms including:

* Authentication
* Login-protected views
* CSRF protection
* Django ORM
* Password hashing
* Permission-based access to protected functionality

---

## 🚀 Future Improvements

Possible future enhancements include:

* Online payment integration
* Google Maps integration
* Advanced property filtering
* Property reviews and ratings
* Real-time notifications
* Email notifications
* Chat between tenants and owners
* Advanced analytics dashboard
* Property availability calendar
* Cloud image storage
* Deployment to a production server

---

## 👨‍💻 Development

Built as a House Rental Management System project using Django and modern web technologies.

### Project Name

**GHARPATTI BAA**

### Application Type

**House Rental Management System**

### Backend

**Django / Python**

### Database

**SQLite**

---

## 📄 License

This project was developed for educational and demonstration purposes.
