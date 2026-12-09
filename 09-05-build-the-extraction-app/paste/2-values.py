
for name, field in result.contents[0].fields.items():
    score = field.confidence or 0   # a value with no score counts as 0
    print(f"{name:<15}{str(field.value)[:19]:<20}{score:.2f}")
