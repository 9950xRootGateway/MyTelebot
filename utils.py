import random


def roll_dice():
    a = random.randint(1, 6)
    return a


def flipcoin():
    liist = ("орел", "решка")
    b = random.choice(liist)
    return b


def generate_password():
    a = random.randint(10000000, 99999999)
    return a


def generate_wish():
    wish = ("гарного дня", "успіхів на роботі/школі")
    a = random.choice(wish)
    return a


def generate_joke():
    joke = ("Коляска на мотоциклі була погано закріплена, тому Олег та Ольга розійшлися красиво.", "Що роблять наші люди, коли їм вимикають світло?Праааавильно!Біжать подивитися, кому ще вимкнули…")
    a = random.choice(joke)
    return a


def generate_quote():
    quote = ("в тебе вийде!!!!", "у деяких людей й такого не ма")
    a = random.choice(quote)
    return a


def predict_future():
    future = ("ти станеш мільярдером", "тобі повезе")
    a = random.choice(future)
    return a


def generate_compliment():
    compliment = ("ти гарний/на", "в тебе гарні очі")
    a = random.choice(compliment)
    return a


def daily_challenge():
    challendge = ("напиши бота", "зроби уроки")
    a = random.choice(challendge)
    return a
