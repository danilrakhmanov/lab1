# Соц. опрос
# Данные опроса: возраст, пол, ответ (да/нет/воздержусь)

data = [
    (25, 'м', 'да'),
    (30, 'ж', 'нет'),
    (22, 'м', 'воздержусь'),
    (35, 'ж', 'да'),
    (28, 'м', 'нет'),
    (40, 'ж', 'да'),
    (19, 'м', 'воздержусь'),
    (45, 'ж', 'нет'),
    (33, 'м', 'да'),
    (27, 'ж', 'воздержусь'),
    (31, 'м', 'да'),
    (38, 'ж', 'нет'),
    (24, 'м', 'да'),
    (29, 'ж', 'воздержусь'),
    (36, 'м', 'нет')
]

# а) Процент ответов среди всех респондентов
total = len(data)
yes = sum(1 for _, _, ans in data if ans == 'да')
no = sum(1 for _, _, ans in data if ans == 'нет')
abstain = sum(1 for _, _, ans in data if ans == 'воздержусь')

print("а) Процент ответов среди всех респондентов:")
print(f"   Да: {yes/total*100:.1f}%")
print(f"   Нет: {no/total*100:.1f}%")
print(f"   Воздержусь: {abstain/total*100:.1f}%")

# б) Статистика по полу
men = [d for d in data if d[1] == 'м']
women = [d for d in data if d[1] == 'ж']

men_total = len(men)
women_total = len(women)

men_yes = sum(1 for _, _, ans in men if ans == 'да')
men_no = sum(1 for _, _, ans in men if ans == 'нет')
men_abstain = sum(1 for _, _, ans in men if ans == 'воздержусь')

women_yes = sum(1 for _, _, ans in women if ans == 'да')
women_no = sum(1 for _, _, ans in women if ans == 'нет')
women_abstain = sum(1 for _, _, ans in women if ans == 'воздержусь')

print("\nб) Статистика по полу:")
print("   Мужчины:")
print(f"     Да: {men_yes/men_total*100:.1f}%")
print(f"     Нет: {men_no/men_total*100:.1f}%")
print(f"     Воздержусь: {men_abstain/men_total*100:.1f}%")
print("   Женщины:")
print(f"     Да: {women_yes/women_total*100:.1f}%")
print(f"     Нет: {women_no/women_total*100:.1f}%")
print(f"     Воздержусь: {women_abstain/women_total*100:.1f}%")
