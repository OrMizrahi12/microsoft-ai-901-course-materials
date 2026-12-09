THRESHOLD = 0.80            # the desk's line: under it, a person checks
for name, field in result.contents[0].fields.items():
    score = field.confidence or 0   # a value with no score counts as 0
    check = "" if score >= THRESHOLD else "  <- a person checks"
    print(f"{name:<15}{str(field.value)[:19]:<20}{score:.2f}{check}")
