# Фототехника
# Данные: бренд, модель, тип (беззеркальный, зеркальный, компактный), цена, разрешение (Мп)

cameras = [
    ('Canon', 'EOS R5', 'беззеркальный', 250000, 45),
    ('Nikon', 'Z7 II', 'беззеркальный', 180000, 45.7),
    ('Sony', 'A7 III', 'беззеркальный', 150000, 24.2),
    ('Canon', 'EOS 5D Mark IV', 'зеркальный', 200000, 30.4),
    ('Nikon', 'D850', 'зеркальный', 190000, 45.7),
    ('Sony', 'A6400', 'беззеркальный', 70000, 24.2),
    ('Canon', 'EOS 90D', 'зеркальный', 90000, 32.5),
    ('Fujifilm', 'X-T4', 'беззеркальный', 120000, 26.1),
    ('Panasonic', 'Lumix G9', 'беззеркальный', 100000, 20.3),
    ('Canon', 'G7X Mark III', 'компактный', 45000, 20.1),
    ('Sony', 'RX100 VII', 'компактный', 80000, 20.1),
    ('Nikon', 'D780', 'зеркальный', 170000, 24.5),
    ('Canon', 'EOS R6', 'беззеркальный', 200000, 20.1),
    ('Sony', 'A7R IV', 'беззеркальный', 300000, 61),
    ('Nikon', 'Z6 II', 'беззеркальный', 140000, 24.5)
]

# а) Средняя цена зеркальных и беззеркальных камер
mirrorless = [c for c in cameras if c[2] == 'беззеркальный']
dslr = [c for c in cameras if c[2] == 'зеркальный']

avg_mirrorless = sum(c[3] for c in mirrorless) / len(mirrorless)
avg_dslr = sum(c[3] for c in dslr) / len(dslr)

print("а) Средняя цена камер:")
print(f"   Беззеркальные: {avg_mirrorless:.0f} руб.")
print(f"   Зеркальные: {avg_dslr:.0f} руб.")

# б) Модели с разрешением > 24 Мп, отсортированные по цене (по убыванию)
high_res = [c for c in cameras if c[4] > 24]
high_res_sorted = sorted(high_res, key=lambda x: x[3], reverse=True)

print("\nб) Модели с разрешением > 24 Мп (по убыванию цены):")
for brand, model, cam_type, price, resolution in high_res_sorted:
    print(f"   {brand} {model} ({cam_type}): {price} руб., {resolution} Мп")
