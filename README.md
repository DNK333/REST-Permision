# Каталог товаров

Учебный Django REST Framework API: модель товара, регистрация в Django Admin и endpoint для получения и создания товаров.

## Запуск

```powershell
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Админ-панель: `http://127.0.0.1:8000/admin/`.

## Проверка API в Postman

Оба запроса отправляются на `http://127.0.0.1:8000/api/products/`.

- `GET` возвращает список товаров, например:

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

  Список будет пустым (`[]`), пока товары не добавлены через `/admin/` или POST.
- `POST` создаёт товар. В Postman выберите **Body → raw → JSON** и отправьте:

```json
{
  "name": "Клавиатура",
  "price": "2500.00",
  "description": "Механическая клавиатура"
}
```

При успешном создании API возвращает статус `201 Created` и JSON нового товара. Запись сохраняется в базе данных и появится в ответе следующего GET-запроса.

## Тесты

```powershell
python manage.py test
```
