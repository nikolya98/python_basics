MENU = {
    'напиток': ['чай', 'кофе', 'сок'],
    'суп': [ 'борщ', 'щи', 'суп-пюре'],
    'десерт': ['торт', 'мороженое', 'фрукты']
}

category = input(f'Выберите категорию из {", ".join(MENU)}: ')

if category not in MENU:
    raise ValueError('Некоррктный выбор')

dish = input(f'Выберите блюдо из {", ".join(dish_name for dish_name in MENU[category])}: ')

if dish not in MENU[category]:
    raise ValueError('Некоррктный выбор')

match dish:
    case 'чай':
        print('К оплате 8 у.е.')
    case 'кофе':
        print('К оплате 8 у.е.')
    case 'сок':
        print('К оплате 10 у.е.')
    case 'борщ':
        print('К оплате 35 у.е.')
    case 'щи':
        print('К оплате 30 у.е.')
    case 'суп-пюре':
        print('К оплате 40 у.е.')
    case 'торт':
        print('К оплате 8 у.е.')
    case 'мороженое':
        print('К оплате 8 у.е.')
    case 'фрукты':
        print('К оплате 8 у.е.')
    case _:
        raise ValueError('Некоррктный выбор')
