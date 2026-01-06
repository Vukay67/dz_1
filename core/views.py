from django.shortcuts import render

def main_page(request):
    popular_products = [
    {
        "id": 1,
        "title": "Беспроводные наушники Redmi Buds 4",
        "description": "Лёгкие Bluetooth-наушники с активным шумоподавлением и до 30 часов автономной работы.",
        "price": 1990,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Redmi+Buds+4"
    },
    {
        "id": 2,
        "title": "Умная колонка Xiaomi Mi Smart Speaker",
        "description": "Компактная умная колонка с голосовым помощником и чистым объёмным звуком.",
        "price": 2490,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Mi+Smart+Speaker"
    },
    {
        "id": 3,
        "title": "Внешний аккумулятор Baseus 20000 mAh",
        "description": "Мощный пауэрбанк с быстрой зарядкой для смартфонов, планшетов и других устройств.",
        "price": 1790,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Baseus+20000mAh"
    }
]
    return render(request, "main_page.html", {'popular_products': popular_products})

def catalog_page(request):

    electronics = [
    {
        "id": 1,
        "title": "Смартфон Redmi Note 12",
        "description": "6.67″ AMOLED, 128 ГБ памяти, мощный аккумулятор 5000 мАч.",
        "price": 17990,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Redmi+Note+12"
    },
    {
        "id": 2,
        "title": "Беспроводные наушники Redmi Buds 4",
        "description": "Активное шумоподавление и до 30 часов автономной работы.",
        "price": 1990,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Redmi+Buds+4"
    },
    {
        "id": 3,
        "title": "Умные часы Xiaomi Mi Band 8",
        "description": "Фитнес-браслет с AMOLED-дисплеем и мониторингом здоровья.",
        "price": 3490,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Mi+Band+8"
    },
    {
        "id": 4,
        "title": "Планшет Samsung Galaxy Tab A9",
        "description": "Компактный планшет для работы, учёбы и развлечений.",
        "price": 15990,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Galaxy+Tab+A9"
    },
    {
        "id": 5,
        "title": "Ноутбук ASUS VivoBook 15",
        "description": "15.6″ экран, процессор Intel Core i5, SSD 512 ГБ.",
        "price": 52990,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=ASUS+VivoBook"
    },
    {
        "id": 6,
        "title": "Внешний аккумулятор Baseus 20000 mAh",
        "description": "Быстрая зарядка и высокая ёмкость для всех устройств.",
        "price": 1790,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Power+Bank+20000"
    },
    {
        "id": 7,
        "title": "Bluetooth-колонка JBL Go 3",
        "description": "Компактная влагозащищённая колонка с мощным звуком.",
        "price": 3990,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=JBL+Go+3"
    },
    {
        "id": 8,
        "title": "Игровая мышь Logitech G102",
        "description": "Точный сенсор и эргономичный дизайн для геймеров.",
        "price": 2990,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Logitech+G102"
    }
]
    home_products = [
    {
        "id": 1,
        "title": "Робот-пылесос Xiaomi Mi Robot Vacuum",
        "description": "Автоматическая уборка с умной навигацией.",
        "price": 23990,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Robot+Vacuum"
    },
    {
        "id": 2,
        "title": "Электрический чайник Philips 1.7 л",
        "description": "Быстрое кипячение и защита от перегрева.",
        "price": 2990,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Philips+Kettle"
    },
    {
        "id": 3,
        "title": "Увлажнитель воздуха Deerma",
        "description": "Поддерживает комфортный уровень влажности в комнате.",
        "price": 3490,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Air+Humidifier"
    },
    {
        "id": 4,
        "title": "Настольная лампа Xiaomi LED",
        "description": "Регулируемая яркость и современный дизайн.",
        "price": 2490,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=LED+Lamp"
    },
    {
        "id": 5,
        "title": "Микроволновая печь LG 20 л",
        "description": "Надёжная микроволновка для быстрого разогрева пищи.",
        "price": 8990,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=LG+Microwave"
    },
    {
        "id": 6,
        "title": "Пылесос Samsung без мешка",
        "description": "Мощное всасывание и простая очистка контейнера.",
        "price": 12990,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Samsung+Vacuum"
    },
    {
        "id": 7,
        "title": "Тостер Bosch на 2 ломтика",
        "description": "Равномерная поджарка и удобное управление.",
        "price": 3990,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Bosch+Toaster"
    },
    {
        "id": 8,
        "title": "Электрическая сковорода Tefal",
        "description": "Антипригарное покрытие для удобного приготовления.",
        "price": 5490,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Tefal+Pan"
    }
]
    accessories = [
    {
        "id": 1,
        "title": "Рюкзак для ноутбука Xiaomi",
        "description": "Вместительный рюкзак с защитным отделением.",
        "price": 2990,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Laptop+Backpack"
    },
    {
        "id": 2,
        "title": "Смарт-чехол для iPhone 14",
        "description": "Защита смартфона и стильный внешний вид.",
        "price": 1490,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=iPhone+Case"
    },
    {
        "id": 3,
        "title": "Защитное стекло 9H",
        "description": "Устойчиво к царапинам и ударам.",
        "price": 490,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Glass+9H"
    },
    {
        "id": 4,
        "title": "USB-C кабель Baseus",
        "description": "Быстрая зарядка и прочная оплётка.",
        "price": 590,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=USB-C+Cable"
    },
    {
        "id": 5,
        "title": "Беспроводная зарядка Samsung",
        "description": "Удобная зарядка без проводов.",
        "price": 2490,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Wireless+Charger"
    },
    {
        "id": 6,
        "title": "Автодержатель для смартфона",
        "description": "Надёжное крепление для автомобиля.",
        "price": 990,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Car+Holder"
    },
    {
        "id": 7,
        "title": "Портмоне из экокожи",
        "description": "Компактное и стильное решение для документов.",
        "price": 1790,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Wallet"
    },
    {
        "id": 8,
        "title": "Солнцезащитные очки Polarized",
        "description": "Защита глаз от ультрафиолета.",
        "price": 1990,
        "currency": "сом",
        "image": "https://placehold.co/300x300?text=Sunglasses"
    }
]
    
    context = {
        'electronics': electronics,
        'home_products': home_products,
        'accessories': accessories
    }

    return render(request, "catalog.html", context)

def contacts_page(request):
    shop_info = [
    {
    "phone": "+996 555 123 456",
    "email": "support@simpleshop.com",
    "address": "г. Бишкек, ул. Примерная, 10",
    }
    ]
    work_schedule = [
    {
        "monday_friday": "09:00 – 18:00",
        "saturday": "10:00 – 16:00",
        "sunday": "выходной"
    }
]

    return render(request, "contacts.html", {'shop_info': shop_info, 'work_schedule': work_schedule})

def help_page(request):
    faq = [
    {
    "how_to_order": "Выберите товар в каталоге и свяжитесь с нами по телефону или электронной почте для оформления заказа.",
    "payment_methods": "Мы принимаем наличные, банковские карты и онлайн-переводы.",
    "delivery_time": "Доставка по городу занимает от 1 до 3 рабочих дней.",
    "return_policy": "Да, возврат возможен в течение 14 дней при сохранении товарного вида.",
    }
    ]
    support =  [
        {
        "email": "support@simpleshop.com",
        "phone": "+996 555 123 456"
    }
    ]

    return render(request, "help.html", {'faq': faq, 'support': support})

