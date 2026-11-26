# Каталог товаров

Учебный Django REST Framework API: модель товара, регистрация в Django Admin и endpoint для получения списка товаров.

## Запуск

```powershell
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Админ-панель: `http://127.0.0.1:8000/admin/`.

## Проверка API в Postman

Создайте запрос `GET http://127.0.0.1:8000/api/products/` и нажмите **Send**. Endpoint возвращает список товаров, например:

```json
[
  {
    "id": 1,
    "name": "Клавиатура",
    "price": "2500.00",
    "description": "Механическая клавиатура"
  }
]
```

Список будет пустым (`[]`), пока товары не добавлены через `/admin/`.

## Тесты

```powershell
python manage.py test
```
