Пользователи (Users)
===================

Модель User
-----------
.. automodule:: users.models
   :members:
   :undoc-members:
   :show-inheritance:

Сериализаторы
------------
.. automodule:: users.serializers
   :members:
   :undoc-members:
   :show-inheritance:

Представления
------------
.. automodule:: users.views
   :members:
   :undoc-members:
   :show-inheritance:

API Endpoints
------------

Регистрация пользователя
~~~~~~~~~~~~~~~~~~~~~~~
**URL**: ``/api/users/register/``
**Method**: ``POST``
**Permissions**: AllowAny

**Request body**:
.. code-block:: json

   {
       "username": "ivan123",
       "email": "ivan@example.com",
       "password": "secure_password",
       "password2": "secure_password",
       "phone": "+71234567890",
       "address": "Москва, ул. Ленина, д.1"
   }

**Response** (201 Created):
.. code-block:: json

   {
       "id": 1,
       "username": "ivan123",
       "email": "ivan@example.com",
       "phone": "+71234567890",
       "address": "Москва, ул. Ленина, д.1"
   }

**Errors**:
* 400 Bad Request - несовпадение паролей или email уже существует

Получение JWT токена
~~~~~~~~~~~~~~~~~~~
**URL**: ``/api/users/token/``
**Method**: ``POST``
**Permissions**: AllowAny

**Request body**:
.. code-block:: json

   {
       "email": "ivan@example.com",
       "password": "secure_password"
   }

**Response** (200 OK):
.. code-block:: json

   {
       "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
       "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
       "user": {
           "id": 1,
           "username": "ivan123",
           "email": "ivan@example.com",
           "phone": "+71234567890",
           "address": "Москва, ул. Ленина, д.1"
       }
   }

Обновление токена
~~~~~~~~~~~~~~~~
**URL**: ``/api/users/token/refresh/``
**Method**: ``POST``
**Permissions**: AllowAny

**Request body**:
.. code-block:: json

   {
       "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
   }

**Response** (200 OK):
.. code-block:: json

   {
       "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
   }

Профиль пользователя
~~~~~~~~~~~~~~~~~~~
**URL**: ``/api/users/profile/``
**Method**: ``GET``, ``PUT``
**Permissions**: IsAuthenticated

**Headers**:
.. code-block::

   Authorization: Bearer <access_token>

**GET Response** (200 OK):
.. code-block:: json

   {
       "id": 1,
       "username": "ivan123",
       "email": "ivan@example.com",
       "phone": "+71234567890",
       "address": "Москва, ул. Ленина, д.1"
   }

**PUT Request body**:
.. code-block:: json

   {
       "username": "ivan_new",
       "phone": "+79876543210",
       "address": "Санкт-Петербург, Невский пр., д.2"
   }