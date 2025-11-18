### ORM
ORM stands for Object-Relational Mapping .

it's a technique that lets you interct with your database using python objects instead of using raw SQL queries , in Django the ORM is build in , and it is what powers out models

it maps:
- python classes(models) -> database tables
- Class attributed -> columns
- python objects (instances) -> to rows of data
---

######  🔄 Example: How ORM works

##### Your model:

`class Bike(models.Model):`
    `name = models.CharField(max_length=100)`
    `price = models.DecimalField(max_digits=6, decimal_places=2`

##### Create a bike:

`bike = Bike(name="Speedster", price=299.99) bike.save()  # INSERT into the database`

##### Get all bikes:

`bikes = Bike.objects.all()  # SELECT * FROM bike`

##### Filter bikes:

`cheap_bikes = Bike.objects.filter(price__lt=300)  # WHERE price < 300`

---

why use ORM?
- 🔒 Avoids SQL injection
    
- 🐍 Lets you use Python, not SQL
    
- 🔄 Keeps code consistent and easy to maintain
    
- 🏎️ Speeds up development
### Models
a model in Django is a Python class that represents a table in database 

Each attribure of the class represents a column in the table. Django uses models to let you create . read . update , and delete data from data bases using Python instead of SQL

---

###### Structure of a model
`from django.db import models`

`class Bike(models.Model):  # Inherits from django.db.models.Model`
    `name = models.CharField(max_length=100)`
    `is_available = models.BooleanField(default=True)`
    `price = models.DecimalField(max_digits=6, decimal_places=2)`
this model tells Django , Hey, I want a table called bike with columns: name , is_available, and price.

---
##### 🛠️ Field Types in Models
| Field Type      | Description                           |
| --------------- | ------------------------------------- |
| `CharField`     | Short text (needs `max_length`)       |
| `TextField`     | Long text                             |
| `IntegerField`  | Whole numbers                         |
| `DecimalField`  | Decimal numbers (money, prices)       |
| `BooleanField`  | True/False                            |
| `DateField`     | Date only                             |
| `DateTimeField` | Date and time                         |
| `ForeignKey`    | Link to another model (relationships) |
###### 📌 Common Parameter Definitions
| **Parameter**              | **What It Means**                                     |
| -------------------------- | ----------------------------------------------------- |
| `null=True`                | Stores `NULL` in the database (at the database level) |
| `blank=True`               | Field can be empty in forms (at the form level)       |
| `default=...`              | Default value if no value is provided                 |
| `unique=True`              | Value must be unique across all rows                  |
| `verbose_name="..."`       | Human-readable name for admin panel or forms          |
| `choices=[(val, label)]`   | Limit values to predefined options                    |
| `auto_now=True`            | Auto-update field with current time on save           |
| `auto_now_add=True`        | Set field to current time only once when created      |
| `upload_to='folder/'`      | Directory where files/images will be uploaded         |
| `on_delete=models.CASCADE` | Delete this object if the related one is delete       |
#####
### python manage.py migrate