SUBSISTENCE_MIN = 19_329  # федеральный ПМ трудоспособного населения 2026 (est.)

BENEFITS = [
    # ─── СЕМЬЯ И ДЕТИ ────────────────────────────────────────────────────────
    {
        'id': 'mat_kapital',
        'name': 'Материнский капитал',
        'description': 'На первого ребёнка — 692 000 ₽, на второго и последующих — 915 000 ₽ (индексация 2026). Можно направить на жильё, образование или пенсию матери.',
        'amount': 'до 915 000 ₽',
        'category': 'Семья и дети',
        'icon': 'baby',
        'priority': 'high',
        'gosuslugi': 'https://www.gosuslugi.ru/600369',
        'criteria': {'children_min': 1},
    },
    {
        'id': 'unified_child_benefit',
        'name': 'Единое пособие на детей до 17 лет',
        'description': 'Ежемесячная выплата малообеспеченным семьям от 50% до 100% прожиточного минимума на ребёнка. В 2026 году ПМ ребёнка — около 18 200 ₽.',
        'amount': 'до 18 200 ₽/мес',
        'category': 'Семья и дети',
        'icon': 'heart',
        'priority': 'high',
        'gosuslugi': 'https://www.gosuslugi.ru/600399',
        'criteria': {'children_min': 1, 'income_ratio_max': 2.0},
    },
    {
        'id': 'multi_family',
        'name': 'Льготы многодетным семьям',
        'description': 'Скидка 30% на ЖКХ, бесплатные лекарства детям до 6 лет, внеочередное место в детсаду, налоговые льготы, бесплатный проезд в регионе.',
        'amount': 'Пакет льгот',
        'category': 'Семья и дети',
        'icon': 'users',
        'priority': 'high',
        'gosuslugi': 'https://www.gosuslugi.ru/category/family',
        'criteria': {'children_min': 3},
    },
    {
        'id': 'birth_lump',
        'name': 'Единовременное пособие при рождении',
        'description': 'Выплачивается при рождении каждого ребёнка. Хотя бы один из родителей должен работать официально. Индексируется ежегодно 1 февраля.',
        'amount': '28 500 ₽',
        'category': 'Семья и дети',
        'icon': 'gift',
        'priority': 'medium',
        'gosuslugi': 'https://www.gosuslugi.ru/600396',
        'criteria': {'children_min': 1},
    },
    {
        'id': 'childcare_benefit',
        'name': 'Пособие по уходу за ребёнком до 1,5 лет',
        'description': '40% от среднего заработка за последние 2 года. В 2026 году максимум — около 57 000 ₽/мес. Выплачивается тому из родителей, кто ухаживает за ребёнком.',
        'amount': 'до 57 000 ₽/мес',
        'category': 'Семья и дети',
        'icon': 'smile',
        'priority': 'high',
        'gosuslugi': 'https://www.gosuslugi.ru/600398',
        'criteria': {'children_min': 1, 'youngest_child_age_max': 2, 'employed': True},
    },
    {
        'id': 'tax_child_deduction',
        'name': 'Налоговый вычет на детей (НДФЛ)',
        'description': 'С 2025 года увеличены лимиты: 1 400 ₽/мес на первого, 2 800 ₽ — на второго, 6 000 ₽ — на третьего и каждого следующего. Лимит дохода — 450 000 ₽/год.',
        'amount': 'до 9 360 ₽/год на ребёнка',
        'category': 'Семья и дети',
        'icon': 'percent',
        'priority': 'medium',
        'gosuslugi': 'https://www.nalog.gov.ru/',
        'criteria': {'children_min': 1, 'employed': True},
    },

    # ─── ЖИЛЬЁ И ЖКХ ─────────────────────────────────────────────────────────
    {
        'id': 'housing_subsidy',
        'name': 'Субсидия на оплату ЖКХ',
        'description': 'Если расходы на коммунальные услуги превышают 22% семейного дохода — государство компенсирует разницу. В ряде регионов порог снижен до 10–15%.',
        'amount': 'до 50% платежей',
        'category': 'Жильё и ЖКХ',
        'icon': 'home',
        'priority': 'high',
        'gosuslugi': 'https://www.gosuslugi.ru/10037',
        'criteria': {'income_ratio_max': 3.0},
    },
    {
        'id': 'family_mortgage',
        'name': 'Семейная ипотека',
        'description': 'Льготная ставка до 6% для семей с детьми. Лимит — до 12 млн ₽ в Москве и СПб, до 6 млн ₽ в других регионах. Программа продлена до 2030 года.',
        'amount': 'Ставка от 6%',
        'category': 'Жильё и ЖКХ',
        'icon': 'key',
        'priority': 'high',
        'gosuslugi': 'https://www.gosuslugi.ru/600180',
        'criteria': {'children_min': 1, 'age_max': 45},
    },
    {
        'id': 'young_family',
        'name': 'Программа «Молодая семья»',
        'description': 'Субсидия 30–35% от расчётной стоимости жилья при покупке или строительстве. Встать в очередь можно через местную администрацию или МФЦ.',
        'amount': 'до 35% стоимости',
        'category': 'Жильё и ЖКХ',
        'icon': 'building',
        'priority': 'medium',
        'gosuslugi': 'https://www.gosuslugi.ru/600393',
        'criteria': {'age_max': 35, 'married': True},
    },
    {
        'id': 'kapremount_elderly',
        'name': 'Компенсация взносов на капремонт',
        'description': 'Одиноко проживающим пенсионерам от 70 лет — скидка 50%, от 80 лет — 100% на взносы в фонд капитального ремонта. Оформляется в соцзащите.',
        'amount': 'до 100% взноса',
        'category': 'Жильё и ЖКХ',
        'icon': 'tool',
        'priority': 'medium',
        'gosuslugi': 'https://www.gosuslugi.ru/',
        'criteria': {'age_min': 70},
    },

    # ─── ЗДОРОВЬЕ ─────────────────────────────────────────────────────────────
    {
        'id': 'disability_complex',
        'name': 'Комплекс льгот инвалидам',
        'description': 'Бесплатные лекарства из перечня ЖНВЛП, льготный проезд, санаторно-курортное лечение раз в год, технические средства реабилитации за счёт государства.',
        'amount': 'Пакет льгот',
        'category': 'Здоровье',
        'icon': 'shield',
        'priority': 'high',
        'gosuslugi': 'https://www.gosuslugi.ru/600215',
        'criteria': {'disability': True},
    },
    {
        'id': 'disability_pension',
        'name': 'Страховая пенсия по инвалидности',
        'description': 'Ежемесячная выплата при I, II или III группе инвалидности независимо от возраста и трудового стажа. Индексируется ежегодно.',
        'amount': 'от 8 700 ₽/мес',
        'category': 'Здоровье',
        'icon': 'activity',
        'priority': 'high',
        'gosuslugi': 'https://www.gosuslugi.ru/10077',
        'criteria': {'disability': True},
    },
    {
        'id': 'ednv_disability',
        'name': 'ЕДВ — ежемесячная денежная выплата',
        'description': 'Инвалидам I группы — 5 100 ₽, II группы — 3 640 ₽, III группы — 2 910 ₽. Инвалидам детства I группы — 5 720 ₽/мес (2026, est.).',
        'amount': 'до 5 720 ₽/мес',
        'category': 'Здоровье',
        'icon': 'credit-card',
        'priority': 'high',
        'gosuslugi': 'https://www.gosuslugi.ru/600212',
        'criteria': {'disability': True},
    },
    {
        'id': 'child_meds',
        'name': 'Бесплатные лекарства детям до 3 лет',
        'description': 'Дети до 3 лет (из многодетных семей — до 6 лет) получают лекарства из утверждённого перечня бесплатно по рецепту врача.',
        'amount': 'Весь перечень ЖНВЛП',
        'category': 'Здоровье',
        'icon': 'pill',
        'priority': 'medium',
        'gosuslugi': 'https://www.gosuslugi.ru/',
        'criteria': {'children_min': 1, 'youngest_child_age_max': 3},
    },
    {
        'id': 'medical_tax_deduction',
        'name': 'Налоговый вычет на лечение',
        'description': 'Возврат 13% от стоимости медицинских услуг и лекарств. Лимит — 150 000 ₽/год. Дорогостоящее лечение — без ограничений по сумме.',
        'amount': 'до 19 500 ₽/год',
        'category': 'Здоровье',
        'icon': 'heart-pulse',
        'priority': 'medium',
        'gosuslugi': 'https://www.gosuslugi.ru/10023',
        'criteria': {'employed': True},
    },

    # ─── ОБРАЗОВАНИЕ ──────────────────────────────────────────────────────────
    {
        'id': 'social_scholarship',
        'name': 'Социальная стипендия',
        'description': 'Студентам из малообеспеченных семей — повышенная стипендия. Оформляется через деканат при предъявлении справки о доходах семьи.',
        'amount': 'от 4 500 ₽/мес',
        'category': 'Образование',
        'icon': 'book-open',
        'priority': 'medium',
        'gosuslugi': 'https://www.gosuslugi.ru/',
        'criteria': {'student': True, 'income_ratio_max': 1.5},
    },
    {
        'id': 'edu_tax_deduction',
        'name': 'Налоговый вычет на обучение',
        'description': 'Возврат 13% от стоимости платного обучения — своего или детей. Лимит: 150 000 ₽/год (своё), 110 000 ₽/год на каждого ребёнка.',
        'amount': 'до 33 800 ₽/год',
        'category': 'Образование',
        'icon': 'graduation-cap',
        'priority': 'medium',
        'gosuslugi': 'https://www.gosuslugi.ru/10023',
        'criteria': {'employed': True},
    },

    # ─── ЗАНЯТОСТЬ ────────────────────────────────────────────────────────────
    {
        'id': 'unemployment_benefit',
        'name': 'Пособие по безработице',
        'description': 'Ежемесячная выплата при постановке на учёт в службу занятости. Первые 3 месяца — 75% прежней зарплаты, следующие 4 — 60%, затем — 45% (не ниже МРОТ).',
        'amount': 'до 14 500 ₽/мес',
        'category': 'Занятость',
        'icon': 'briefcase',
        'priority': 'high',
        'gosuslugi': 'https://www.gosuslugi.ru/10025',
        'criteria': {'unemployed': True, 'age_max': 65},
    },
    {
        'id': 'self_employed_support',
        'name': 'Поддержка самозанятых',
        'description': 'Льготные займы до 500 000 ₽ через «Мой бизнес», гарантийная поддержка по кредитам, бесплатные обучающие программы и акселераторы.',
        'amount': 'Займы от 4%',
        'category': 'Занятость',
        'icon': 'laptop',
        'priority': 'medium',
        'gosuslugi': 'https://мойбизнес.рф/',
        'criteria': {'self_employed': True},
    },
    {
        'id': 'retraining',
        'name': 'Бесплатное переобучение',
        'description': 'Центр занятости оплачивает профессиональную переподготовку безработных по востребованным специальностям. В 2026 году — расширенный список программ.',
        'amount': 'Бесплатно',
        'category': 'Занятость',
        'icon': 'refresh-cw',
        'priority': 'medium',
        'gosuslugi': 'https://www.gosuslugi.ru/10025',
        'criteria': {'unemployed': True},
    },

    # ─── ПЕНСИЯ ───────────────────────────────────────────────────────────────
    {
        'id': 'old_age_pension',
        'name': 'Страховая пенсия по старости',
        'description': 'Ежемесячная выплата при достижении пенсионного возраста (60 лет — женщины, 65 — мужчины) при наличии стажа и пенсионных баллов.',
        'amount': 'в среднем 25 000 ₽',
        'category': 'Пенсия',
        'icon': 'sun',
        'priority': 'high',
        'gosuslugi': 'https://www.gosuslugi.ru/10055',
        'criteria': {'age_min': 60},
    },
    {
        'id': 'pension_supplement',
        'name': 'Социальная доплата к пенсии',
        'description': 'Если пенсия ниже прожиточного минимума пенсионера — государство доплачивает до его уровня автоматически (в 2026 ПМП — около 16 300 ₽).',
        'amount': 'до ПМП региона',
        'category': 'Пенсия',
        'icon': 'trending-up',
        'priority': 'high',
        'gosuslugi': 'https://www.gosuslugi.ru/',
        'criteria': {'age_min': 60, 'income_ratio_max': 1.2},
    },
    {
        'id': 'veteran_benefits',
        'name': 'Льготы ветеранам труда',
        'description': 'Скидка 50% на ЖКХ, бесплатный проезд в городском транспорте, льготное зубопротезирование, приоритет при направлении в санатории.',
        'amount': '50% на ЖКХ + льготы',
        'category': 'Пенсия',
        'icon': 'award',
        'priority': 'high',
        'gosuslugi': 'https://www.gosuslugi.ru/10061',
        'criteria': {'veteran': True},
    },

    # ─── МАЛОИМУЩИМ ───────────────────────────────────────────────────────────
    {
        'id': 'social_assistance',
        'name': 'Государственная социальная помощь',
        'description': 'Ежемесячные и единовременные выплаты гражданам, чей доход ниже прожиточного минимума. Оформляется в органах социальной защиты населения.',
        'amount': 'до 6 500 ₽/мес',
        'category': 'Малоимущим',
        'icon': 'hand-helping',
        'priority': 'high',
        'gosuslugi': 'https://www.gosuslugi.ru/10033',
        'criteria': {'income_ratio_max': 1.0},
    },
    {
        'id': 'social_contract',
        'name': 'Социальный контракт',
        'description': 'До 350 000 ₽ на открытие дела, до 30 000 ₽ на обучение, 50 000 ₽ на инвентарь — в обмен на индивидуальный план выхода из бедности.',
        'amount': 'до 350 000 ₽',
        'category': 'Малоимущим',
        'icon': 'file-check',
        'priority': 'high',
        'gosuslugi': 'https://www.gosuslugi.ru/600235',
        'criteria': {'income_ratio_max': 1.5},
    },
]


def _income_ratio(income: float) -> float:
    return income / SUBSISTENCE_MIN if income else 999.0


def find_benefits(profile: dict) -> dict:
    age = int(profile.get('age', 0))
    income = float(profile.get('income', 0))
    children = int(profile.get('children', 0))
    youngest = int(profile.get('youngest_child_age', 99)) if children > 0 else 99
    married = str(profile.get('married', 'false')).lower() == 'true'
    employment = profile.get('employed', 'employed')
    disability = bool(profile.get('disability', False))
    veteran = bool(profile.get('veteran', False))
    student_cb = bool(profile.get('student', False))

    is_employed = employment == 'employed'
    is_unemployed = employment == 'unemployed'
    is_self_employed = employment == 'self_employed'
    is_student = employment == 'student' or student_cb

    ratio = _income_ratio(income)

    matched = []
    for b in BENEFITS:
        c = b.get('criteria', {})

        if 'children_min' in c and children < c['children_min']:
            continue
        if 'youngest_child_age_max' in c and youngest > c['youngest_child_age_max']:
            continue
        if 'age_min' in c and age < c['age_min']:
            continue
        if 'age_max' in c and age > c['age_max']:
            continue
        if 'income_ratio_max' in c and ratio > c['income_ratio_max']:
            continue
        if 'married' in c and c['married'] != married:
            continue
        if c.get('employed') is True and not is_employed:
            continue
        if c.get('unemployed') is True and not is_unemployed:
            continue
        if c.get('self_employed') is True and not is_self_employed:
            continue
        if c.get('student') is True and not is_student:
            continue
        if c.get('disability') is True and not disability:
            continue
        if c.get('veteran') is True and not veteran:
            continue

        matched.append({
            'id': b['id'],
            'name': b['name'],
            'description': b['description'],
            'amount': b['amount'],
            'category': b['category'],
            'icon': b['icon'],
            'priority': b['priority'],
            'gosuslugi': b['gosuslugi'],
        })

    order = {'high': 0, 'medium': 1, 'low': 2}
    matched.sort(key=lambda x: order.get(x['priority'], 2))

    return {
        'total': len(matched),
        'benefits': matched,
        'income_ratio': round(ratio, 2),
    }
