records = [
    {"title": "Лекция по Мат", "category": "Лекции", "amount": 2},
    {"title": "Практика по Физик", "category": "Практика", "amount": 4},
    {"title": "Семинар по языкам програм", "category": "Семинары", "amount": 2},
    {"title": "Практика по иностр", "category": "Практика", "amount": 3},
    {"title": "Практика по истор", "category": "Практика", "amount": 1}]
category_hours = {}
for record in records:
    category = record["category"]
    hours = record.get("amount", 0)
    category_hours[category] = category_hours.get(category, 0) + hours
for category in sorted(category_hours):
    print(f"{category}: {category_hours[category]}")