# UML-диаграмма проекта интернет-магазина
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│ User │ │ Product │ │ Category │
├─────────────────┤ ├─────────────────┤ ├─────────────────┤
│ id │ │ id │ │ id │
│ username │ │ seller_id (FK) │──────▶│ name │
│ email │ │ category_id (FK)│──────▶│ slug │
│ password │ │ name │ │ description │
│ phone │ │ slug │ └─────────────────┘
│ address │ │ description │
│ date_joined │ │ price │
└─────────────────┘ │ stock │
│ │ available │
│ │ created_at │
│ │ updated_at │
│ └─────────────────┘
│ │
│ │
│ ┌────────┴────────┐
│ │ OrderItem │
│ ├─────────────────┤
│ │ id │
│ │ order_id (FK) │
│ │ product_id (FK) │
│ │ product_name │
│ │ product_price │
│ │ quantity │
│ └─────────────────┘
│ ▲
│ │
│ ┌────────┴────────┐
│ │ Order           │
│ ├─────────────────┤
│ │ id              │
└▶│ user_id (FK)    │
│ first_name      │
│ last_name       │
│ email           │
│ phone           │
│ address         │
│ city            │
│ postal_code     │
│ status          │
│ total_amount    │
│ created_at      │
│ updated_at      │
└─────────────────┘
│
│
┌────────┴────────┐
│ Cart │
├─────────────────┤
│ id │
│ user_id (FK) │
│ created_at │
│ updated_at │
└─────────────────┘
│
│
┌────────┴────────┐
│ CartItem │
├─────────────────┤
│ id │
│ cart_id (FK) │
│ product_id (FK) │
│ quantity │
└─────────────────┘

## Отношения между моделями:

1. **User → Product**: Один пользователь может создавать много товаров (One-to-Many)
2. **Category → Product**: Одна категория может содержать много товаров (One-to-Many)
3. **User → Cart**: Один пользователь имеет одну корзину (One-to-One)
4. **Cart → CartItem**: Одна корзина может содержать много элементов (One-to-Many)
5. **Product → CartItem**: Один товар может быть во многих корзинах (One-to-Many)
6. **User → Order**: Один пользователь может иметь много заказов (One-to-Many)
7. **Order → OrderItem**: Один заказ может содержать много элементов (One-to-Many)
8. **Product → OrderItem**: Один товар может быть во многих заказах (One-to-Many)