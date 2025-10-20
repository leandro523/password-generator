import random

alfabeto = "abcdefghijklmnopqrstuvwxyz"

ALFABETO = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

numeri = '1234567890'

first = 0
second = 0
third = 0
fourth = 0
fifth = 0
sixt = 0
seventh = 0
eight = 0

letter1 = random.randint(1,2)
if letter1 == 1:
    first = random.randint(1,2)
    if first == 1:
        letter1 = (random.choice(alfabeto))
    else:
        letter1 = (random.choice(ALFABETO))
else:
    letter1 = (random.choice(numeri))

letter2 = random.randint(1,2)
if letter2 == 1:
    second = random.randint(1,2)
    if second == 1:
        letter2 = (random.choice(alfabeto))
    else:
        letter2 = (random.choice(ALFABETO))
else:
    letter2 = (random.choice(numeri))

letter3 = random.randint(1,2)
if letter3 == 1:
    third = random.randint(1,2)
    if third == 1:
        letter3 = (random.choice(alfabeto))
    else:
        letter3 = (random.choice(ALFABETO))
else:
    letter3 = (random.choice(numeri))

letter4 = random.randint(1,2)
if letter4 == 1:
    fourth = random.randint(1,2)
    if fourth == 1:
        letter4 = (random.choice(alfabeto))
    else:
        letter4 = (random.choice(ALFABETO))
else:
    letter4 = (random.choice(numeri))

letter5 = random.randint(1,2)
if letter5 == 1:
    fifth = random.randint(1,2)
    if fifth == 1:
        letter5 = (random.choice(alfabeto))
    else:
        letter5 = (random.choice(ALFABETO))
else:
    letter5 = (random.choice(numeri))

letter6 = random.randint(1,2)
if letter6 == 1:
    sixth = random.randint(1,2)
    if sixth == 1:
        letter6 = (random.choice(alfabeto))
    else:
        letter6 = (random.choice(ALFABETO))
else:
    letter6 = (random.choice(numeri))

letter7 = random.randint(1,2)
if letter7 == 1:
    seventh = random.randint(1,2)
    if seventh == 1:
        letter7 = (random.choice(alfabeto))
    else:
        letter7 = (random.choice(ALFABETO))
else:
    letter7 = (random.choice(numeri))

letter8 = random.randint(1,2)
if letter8 == 1:
    eight = random.randint(1,2)
    if eight == 1:
        letter8 = (random.choice(alfabeto))
    else:
        letter8 = (random.choice(ALFABETO))
else:
    letter8 = (random.choice(numeri))

print(f"{letter1}{letter2}{letter3}{letter4}{letter5}{letter6}{letter7}{letter8}")
