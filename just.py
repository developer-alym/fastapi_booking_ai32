1. pip install fastapi
2. mysite/
    admin/
        __init__.py
    api/
        __init__.py
    db/
        __init__.py
3. db/
    database.py
4. db/
    models.py
5. db/
    schema.py
6. ORM -> alembic:

        pip install alembic
        alembic revision --autogenerate
        alembic upgrade head

7. api/
    user_profile.py -> (get/get(id), post, put, delete)
    category.py -> (get/get(id), post, put, delete)
    sub_category.py -> (get/get(id), post, put, delete)
    product.py -> (get/get(id), post, put, delete)
    image_product.py -> (get/get(id), post, put, delete)
    review.py -> (get/get(id), post, put, delete)

8. authorization - jwt -> (register, login, logout, generate_access_token)
9. admin -> sqladmin
10. FastAPI(booking) + Docker - > AWS(Server)



