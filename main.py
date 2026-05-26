from flask import Flask, render_template, request, session
import random
import hashlib
import os
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'gaming_secret_key_2024'

# ============================================
# БАЗА ИГР СО ВСЕГО МИРА (по эмоциональному подбору)
# ============================================

GAMES_DB = {
    "positive": [
        # РОССИЯ
        {
            "title": "Atomic Heart",
            "year": 2023,
            "country": "Россия",
            "developer": "Mundfish",
            "genre": "Экшен, FPS",
            "platforms": "PC, PS4, PS5, Xbox One, Xbox Series",
            "mood_match": "Когда чувствуешь прилив сил и хочешь крутых приключений",
            "facts": "Первая российская AAA-игра с бюджетом более $25 млн. В озвучке участвовали актёры из 'Бригады'!",
            "reason": "заряжает энергией и дарит ощущение мощи в альтернативном СССР",
            "audio_lang": ["Русский", "Английский"],
            "subtitle_lang": ["Русские", "Английские", "Немецкие", "Французские"]
        },
        {
            "title": "Black Book",
            "year": 2021,
            "country": "Россия",
            "developer": "Morteshka",
            "genre": "RPG, Карточная игра, Приключение",
            "platforms": "PC, PS4, Xbox One, Switch",
            "mood_match": "Когда хочешь погрузиться в мистику и народные сказания",
            "facts": "Сюжет основан на фольклоре коми-пермяков. У игры 15 концовок!",
            "reason": "увлекает в мир славянской мифологии и заставляет думать",
            "audio_lang": ["Русский", "Английский"],
            "subtitle_lang": ["Русские", "Английские", "Китайские", "Немецкие"]
        },
        # ЯПОНИЯ
        {
            "title": "Stray",
            "year": 2022,
            "country": "Япония/Франция",
            "developer": "BlueTwelve Studio",
            "genre": "Приключение, Головоломка",
            "platforms": "PC, PS4, PS5",
            "mood_match": "Когда хочется уюта, тепла и исследовать мир глазами кота",
            "facts": "Создатели вдохновлялись своим котом по кличке Мурта. В игре нет диалогов!",
            "reason": "согревает душу и дарит ощущение приключения без стресса",
            "audio_lang": ["Звуки"],
            "subtitle_lang": ["Русские", "Английские", "Японские", "Китайские"]
        },
        {
            "title": "Kirby and the Forgotten Land",
            "year": 2022,
            "country": "Япония",
            "developer": "HAL Laboratory, Nintendo",
            "genre": "Платформер, Приключение",
            "platforms": "Nintendo Switch",
            "mood_match": "Когда нужны яркие цвета и беззаботное веселье",
            "facts": "Первый полностью 3D-платформер в серии Kirby. Продано более 6 млн копий!",
            "reason": "дарит детскую радость и улыбку от уха до уха",
            "audio_lang": ["Японский", "Английский"],
            "subtitle_lang": ["Русские", "Английские", "Японские"]
        },
        # ФРАНЦИЯ
        {
            "title": "Hades",
            "year": 2020,
            "country": "Франция/США",
            "developer": "Supergiant Games",
            "genre": "Roguelite, Экшен",
            "platforms": "PC, PS4, PS5, Xbox, Switch, iOS",
            "mood_match": "Когда нужно почувствовать себя непобедимым героем",
            "facts": "Первая игра, получившая премию Hugo Award за лучшую игру. Озвучено более 21 тысячи строк!",
            "reason": "затягивает своей динамикой и дарит чувство прогресса после каждой смерти",
            "audio_lang": ["Английский"],
            "subtitle_lang": ["Русские", "Английские", "Французские", "Немецкие"]
        },
        {
            "title": "Stray Gods: The Roleplaying Musical",
            "year": 2023,
            "country": "Австралия/Франция",
            "developer": "Summerfall Studios",
            "genre": "Музыкальная RPG, Визуальная новелла",
            "platforms": "PC, PS4, PS5, Xbox, Switch",
            "mood_match": "Когда душа просит творчества и эмоциональных переживаний",
            "facts": "Создатели пригласили композитора из 'Buffy: The Musical'. Первая музыкальная RPG!",
            "reason": "погружает в мир музыки и мифов, дарит вдохновение",
            "audio_lang": ["Английский"],
            "subtitle_lang": ["Русские", "Английские", "Французские"]
        },
        # ГЕРМАНИЯ
        {
            "title": "Shadow Tactics: Blades of the Shogun",
            "year": 2016,
            "country": "Германия",
            "developer": "Mimimi Games",
            "genre": "Тактика, Стелс",
            "platforms": "PC, PS4, Xbox One",
            "mood_match": "Когда хочется испытать свой ум и терпение",
            "facts": "Команда из 25 человек создала игру, признанную духовным наследником Commandos!",
            "reason": "бросает вызов интеллекту и награждает за находчивость",
            "audio_lang": ["Английский", "Немецкий"],
            "subtitle_lang": ["Русские", "Английские", "Немецкие", "Китайские"]
        },
        # ПОЛЬША
        {
            "title": "The Witcher 3: Wild Hunt",
            "year": 2015,
            "country": "Польша",
            "developer": "CD Projekt Red",
            "genre": "RPG, Открытый мир",
            "platforms": "PC, PS4, PS5, Xbox, Switch",
            "mood_match": "Когда хочешь эпического приключения на сотни часов",
            "facts": "Получил более 250 наград 'Игра года'. Бесплатные DLC в подарок!",
            "reason": "дарит незабываемые эмоции и свободу выбора в мрачном фэнтези",
            "audio_lang": ["Английский", "Польский"],
            "subtitle_lang": ["Русские", "Английские", "Польские", "Французские"]
        },
        # ИНДИЯ
        {
            "title": "Raji: An Ancient Epic",
            "year": 2020,
            "country": "Индия",
            "developer": "Nodding Heads Games",
            "genre": "Экшен, Приключение",
            "platforms": "PC, PS4, Xbox, Switch",
            "mood_match": "Когда хочешь увидеть незнакомую культуру и мифологию",
            "facts": "Первая индийская игра на Nintendo Switch. Основана на эпосах 'Махабхарата' и 'Рамаяна'!",
            "reason": "открывает новый мир индийской мифологии через красивый геймплей",
            "audio_lang": ["Английский", "Хинди"],
            "subtitle_lang": ["Русские", "Английские", "Китайские", "Японские"]
        }
    ],

    "neutral": [
        # РОССИЯ
        {
            "title": "Pathologic 2",
            "year": 2019,
            "country": "Россия",
            "developer": "Ice-Pick Lodge",
            "genre": "Симулятор выживания, Психологический хоррор",
            "platforms": "PC, PS4, Xbox One",
            "mood_match": "Когда хочется глубокого смысла и философских размышлений",
            "facts": "Игра просчитана на 12 дней по 2 реальных часа каждый. Сценарий написал математик!",
            "reason": "заставляет задуматься о жизни, смерти и выборе",
            "audio_lang": ["Английский", "Русский"],
            "subtitle_lang": ["Русские", "Английские"]
        },
        {
            "title": "Beholder",
            "year": 2016,
            "country": "Россия",
            "developer": "Warm Lamp Games",
            "genre": "Симулятор, Стратегия",
            "platforms": "PC, PS4, Xbox, Switch, iOS, Android",
            "mood_match": "Когда хочешь почувствовать себя в роли наблюдателя",
            "facts": "Вдохновлена романом '1984' Оруэлла. У игры 10 концовок!",
            "reason": "показывает обратную сторону тоталитарного режима через управление домом",
            "audio_lang": ["Английский", "Русский"],
            "subtitle_lang": ["Русские", "Английские", "Немецкие"]
        },
        # США (но с необычным подходом)
        {
            "title": "Disco Elysium - The Final Cut",
            "year": 2019,
            "country": "Эстония/США",
            "developer": "ZA/UM",
            "genre": "RPG, Детектив",
            "platforms": "PC, PS4, PS5, Xbox, Switch",
            "mood_match": "Когда хочется погрузиться в диалоги и психологию",
            "facts": "Сценаристы никогда не работали в играх до этого. Получила 4 награды BAFTA!",
            "reason": "затягивает разговорами с 24 голосами в голове главного героя",
            "audio_lang": ["Английский"],
            "subtitle_lang": ["Русские", "Английские", "Французские", "Немецкие"]
        },
        # КИТАЙ
        {
            "title": "Genshin Impact",
            "year": 2020,
            "country": "Китай",
            "developer": "HoYoverse (miHoYo)",
            "genre": "Action RPG, Открытый мир",
            "platforms": "PC, PS4, PS5, iOS, Android",
            "mood_match": "Когда хочется красивых пейзажей и спокойного исследования",
            "facts": "Бюджет разработки превысил $100 млн. Более 60 млн игроков в первый месяц!",
            "reason": "дарит атмосферу аниме-приключения и свободы",
            "audio_lang": ["Китайский", "Японский", "Английский", "Корейский"],
            "subtitle_lang": ["Русские", "Английские", "Китайские", "Японские"]
        },
        # ШВЕЦИЯ
        {
            "title": "Minecraft",
            "year": 2011,
            "country": "Швеция",
            "developer": "Mojang Studios",
            "genre": "Песочница, Выживание",
            "platforms": "Все платформы",
            "mood_match": "Когда нужен покой и возможность творить без границ",
            "facts": "Продано более 300 млн копий - вторая в мире по продажам после Tetris!",
            "reason": "позволяет строить любые миры и никуда не спешить",
            "audio_lang": ["Английский"],
            "subtitle_lang": ["Русские", "Английские", "Китайские", "Французские", "Немецкие"]
        },
        # КАНАДА
        {
            "title": "Celeste",
            "year": 2018,
            "country": "Канада",
            "developer": "Maddy Makes Games",
            "genre": "Платформер, Пиксельная графика",
            "platforms": "PC, PS4, Xbox, Switch, iOS, Android",
            "mood_match": "Когда хочешь сложный, но честный вызов и историю о себе",
            "facts": "Уровни создавались с учётом психологии игрока. Помогает справляться с тревожностью!",
            "reason": "рассказывает историю о принятии себя через трудный геймплей",
            "audio_lang": ["Английский"],
            "subtitle_lang": ["Русские", "Английские", "Французские", "Немецкие"]
        }
    ],

    "negative": [
        # РОССИЯ
        {
            "title": "A Space for the Unbound",
            "year": 2023,
            "country": "Индонезия/Россия",
            "developer": "Mojiken Studio",
            "genre": "Приключение, Психологическая драма",
            "platforms": "PC, PS4, PS5, Xbox, Switch",
            "mood_match": "Когда нужно тёплое и трогательное приключение",
            "facts": "Сюжет основан на реальном опыте разработчиков в 90-х. Игра лечит душу!",
            "reason": "рассказывает трогательную историю о взрослении и прощании",
            "audio_lang": ["Английский"],
            "subtitle_lang": ["Русские", "Английские", "Индонезийские"]
        },
        {
            "title": "The Void",
            "year": 2008,
            "country": "Россия",
            "developer": "Ice-Pick Lodge",
            "genre": "Психологический хоррор, Выживание",
            "platforms": "PC",
            "mood_match": "Когда хочется погрузиться в атмосферу и забыться",
            "facts": "Игра не про ресурсы, а про цвета. Каждый цвет уникален и важен!",
            "reason": "затягивает в свой мрачный и завораживающий мир",
            "audio_lang": ["Английский", "Русский"],
            "subtitle_lang": ["Русские", "Английские"]
        },
        # ЯПОНИЯ (успокаивающие и милые игры)
        {
            "title": "Animal Crossing: New Horizons",
            "year": 2020,
            "country": "Япония",
            "developer": "Nintendo",
            "genre": "Симулятор жизни",
            "platforms": "Nintendo Switch",
            "mood_match": "Когда хочется уюта, заботы и милоты",
            "facts": "За первый месяц продано более 13 млн копий. Реальный рай для интроверта!",
            "reason": "лечит тревожность и дарит ощущение заботы о ком-то",
            "audio_lang": ["Японский", "Английский"],
            "subtitle_lang": ["Русские", "Английские", "Японские", "Китайские"]
        },
        {
            "title": "Journey",
            "year": 2012,
            "country": "США/Япония",
            "developer": "Thatgamecompany",
            "genre": "Приключение, Артхаус",
            "platforms": "PC, PS3, PS4, iOS",
            "mood_match": "Когда хочется уединения и ощущения чего-то большего",
            "facts": "Музыка к игре номинировалась на Грэмми. Нет ни слова диалогов!",
            "reason": "дарит чувство связи с другим человеком без слов и успокаивает",
            "audio_lang": ["Без диалогов"],
            "subtitle_lang": ["Без текста"]
        },
        # МЕКСИКА
        {
            "title": "Gris",
            "year": 2018,
            "country": "Испания/Мексика",
            "developer": "Nomada Studio",
            "genre": "Платформер, Артхаус",
            "platforms": "PC, PS4, PS5, Xbox, Switch, iOS, Android",
            "mood_match": "Когда нужно пережить печаль и найти свет",
            "facts": "Название переводится с испанского как 'серый'. Игра без смерти и Game Over!",
            "reason": "помогает прожить грусть и увидеть краски жизни снова",
            "audio_lang": ["Без диалогов"],
            "subtitle_lang": ["Без текста"]
        },
        # ВЕЛИКОБРИТАНИЯ
        {
            "title": "Untitled Goose Game",
            "year": 2019,
            "country": "Австралия/Великобритания",
            "developer": "House House",
            "genre": "Головоломка, Стелс-комедия",
            "platforms": "PC, PS4, Xbox, Switch",
            "mood_match": "Когда нужен глупый, но искренний смех",
            "facts": "Озвучка гуся - это звуки, записанные креативным директором. Продано более 1 млн копий!",
            "reason": "позволяет хулиганить и смеяться без последствий",
            "audio_lang": ["Звуки гуся"],
            "subtitle_lang": ["Русские", "Английские", "Французские"]
        },
        # ФИНЛЯНДИЯ
        {
            "title": "Stardew Valley",
            "year": 2016,
            "country": "Финляндия/США",
            "developer": "ConcernedApe (Eric Barone)",
            "genre": "Симулятор фермы, RPG",
            "platforms": "Все платформы",
            "mood_match": "Когда хочется простой жизни и заботы о растениях",
            "facts": "Один человек создал всю игру: код, графика, музыка, сюжет!",
            "reason": "создаёт уютную атмосферу, где никто не торопит",
            "audio_lang": ["Английский"],
            "subtitle_lang": ["Русские", "Английские", "Французские", "Немецкие", "Японские"]
        }
    ]
}

# ============================================
# ЗАПОМИНАЕМ ПОСЛЕДНИЕ РЕКОМЕНДАЦИИ
# ============================================
last_recommendations = {
    "positive": [],
    "neutral": [],
    "negative": []
}


# ============================================
# УЛУЧШЕННЫЙ АНАЛИЗ НАСТРОЕНИЯ
# ============================================
def analyze_sentiment(text):
    """Анализирует настроение по тексту и эмоциональным маркерам"""

    if not text or len(text.strip()) < 2:
        return "neutral", "нейтральное", 50, "Напиши немного о том, что ты чувствуешь..."

    text_lower = text.lower().strip()

    # Расширенный словарь для игрового контекста
    positive_words = [
        'хорош', 'отличн', 'супер', 'радость', 'счасть', 'прекрасн', 'люблю',
        'круто', 'классно', 'весело', 'смех', 'улыб', 'позитив', 'прикольно',
        'обалденно', 'шикарно', 'великолепно', 'восторг', 'кайф', 'здорово',
        'лучший', 'огонь', 'клево', 'энергия', 'бодр', 'горжусь', 'побед',
        'драйв', 'экшн', 'активен', 'сил', 'бодрость', 'взлетел'
    ]

    negative_words = [
        'плох', 'ужасн', 'грусть', 'печаль', 'злой', 'ненавиж', 'плак',
        'больно', 'страшн', 'одинок', 'слез', 'грустн', 'депресс', 'тоска',
        'обид', 'злость', 'бесит', 'устал', 'надоел', 'тяжело', 'боль',
        'кризис', 'апатия', 'пустота', 'выгорел', 'бессил', 'сдался', 'усталость'
    ]

    # Проверка на эмодзи
    if '😊' in text or '😍' in text or '🎉' in text or '🥳' in text:
        return "positive", "хорошее, игривое", 88, "Твои эмодзи выдают отличное настроение для игр!"
    if '😔' in text or '😢' in text or '😭' in text or '🫠' in text:
        return "negative", "грустное, уставшее", 82, "Вижу грустные смайлики. Сейчас важно отдохнуть и восстановиться"
    if '😐' in text or '🤔' in text or '💭' in text:
        return "neutral", "задумчивое", 65, "Ты в размышлениях... Выбери игру под настроение"

    positive_count = sum(2 if len(word) > 6 else 1 for word in positive_words if word in text_lower)
    negative_count = sum(2 if len(word) > 6 else 1 for word in negative_words if word in text_lower)

    total = positive_count + negative_count

    if total == 0:
        if '!' in text or '?' in text:
            return "neutral", "энергичное", 60, "Твоя интонация интригует! Что-то интересное?"
        elif '...' in text:
            return "negative", "утомлённое", 65, "Чувствуется лёгкая усталость... Время расслабиться"
        else:
            return "neutral", "спокойное", 55, "Спокойный, ровный настрой. Самое время для уютной игры"

    if positive_count > negative_count:
        confidence = min(96, 55 + int((positive_count / total) * 41))
        return "positive", "энергичное и радостное", confidence, "Твоя энергия зашкаливает! Нужны драйвовые игры 🔥"
    elif negative_count > positive_count:
        confidence = min(96, 55 + int((negative_count / total) * 41))
        return "negative", "спокойное или уставшее", confidence, "Чувствуется усталость или желание уюта... Ищем нежные игры 🍃"
    else:
        return "neutral", "уравновешенное", 60, "И позитив, и грусть в равной степени. Сбалансированный подход к играм"


# ============================================
# РЕКОМЕНДАЦИЯ ИГР
# ============================================
def recommend_games(mood, user_text, mood_ru):
    """Подбирает 3 игры под эмоциональное состояние"""
    global last_recommendations

    all_games = GAMES_DB.get(mood, GAMES_DB["neutral"]).copy()

    if not all_games:
        return [{
            "title": "Игра скоро появится",
            "year": 2024,
            "country": "Будущее",
            "developer": "Разработчики",
            "genre": "Рекомендация",
            "platforms": "Везде",
            "mood_match": f"Твоё настроение: {mood_ru}",
            "facts": "База игр пополняется ежедневно",
            "reason": "Напиши ещё что-то о своих эмоциях, и я подберу игру точнее",
            "audio_lang": ["Любой"],
            "subtitle_lang": ["Любые"]
        }] * 3

    last_used = last_recommendations.get(mood, []).copy()

    # Используем хэш текста для разнообразия
    text_hash = int(hashlib.md5(user_text.encode()).hexdigest()[:8], 16)

    # Фильтруем недавно показанные
    available_games = [g for g in all_games if g['title'] not in last_used]

    if len(available_games) < 3:
        available_games = all_games.copy()
        last_recommendations[mood] = []

    # Перемешиваем с учётом хэша
    random.seed(text_hash)
    random.shuffle(available_games)
    random.seed()

    selected = available_games[:3]

    # Запоминаем выбранные игры
    for game in selected:
        if game['title'] not in last_recommendations[mood]:
            last_recommendations[mood].append(game['title'])

    if len(last_recommendations[mood]) > 6:
        last_recommendations[mood] = last_recommendations[mood][-6:]

    return selected


# ============================================
# ГЛАВНАЯ СТРАНИЦА
# ============================================
@app.route('/', methods=['GET', 'POST'])
def index():
    result_data = {
        'user_text': '',
        'recommendation': None,
        'mood_label': None,
        'confidence': 50,
        'analysis_details': None,
        'games': []
    }

    if request.method == 'POST':
        user_text = request.form.get('message', '').strip()
        result_data['user_text'] = user_text

        if user_text:
            mood, mood_label, confidence, analysis_details = analyze_sentiment(user_text)

            # Добавляем эмодзи
            emoji_map = {
                "positive": "🎮⚡",
                "neutral": "🎮🤔",
                "negative": "🎮🍃"
            }
            mood_emoji = emoji_map.get(mood, "🎮")

            result_data['mood_label'] = f"{mood_emoji} {mood_label}"
            result_data['confidence'] = confidence
            result_data['analysis_details'] = analysis_details

            games = recommend_games(mood, user_text, mood_label)
            result_data['games'] = games
            result_data['recommendation'] = f"Именно эти игры лучше всего откликаются на твоё состояние:"

    return render_template('index.html', **result_data)


if __name__ == '__main__':
    print("""
    ╔══════════════════════════════════════════════════════════════════╗
    ║                   🎮 ИГРОВОЙ СОВЕТНИК 1.0 🎮                     ║
    ║                                                                  ║
    ║  🎯 ОСОБЕННОСТИ:                                                 ║
    ║     - Игры со всего мира (Россия, Япония, Франция, Китай...)    ║
    ║     - Подбор по эмоциональному состоянию                         ║
    ║     - Информация о языках озвучки и субтитров                    ║
    ║     - Защита от повторов рекомендаций                            ║
    ║                                                                  ║
    ║  🔗 Открой в браузере: http://127.0.0.1:5000                   ║
    ║                                                                  ║
    ║  💡 ПРИМЕРЫ ЗАПРОСОВ:                                           ║
    ║     'Я полон энергии и хочу экшена!'                             ║
    ║     'Устал, хочется чего-то уютного и спокойного'               ║
    ║     'Хочу подумать и погрузиться в историю'                      ║
    ╚══════════════════════════════════════════════════════════════════╝
    """)
    app.run(debug=True)