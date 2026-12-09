THRESHOLD = 0.80            # the desk's line: under it, a person checks
with open("media/open-reports.csv", encoding="utf-8") as file:
    known_tags = {row["tag"] for row in csv.DictReader(file)}  # each report's tag

for name, field in result.contents[0].fields.items():
    score = field.confidence or 0   # a value with no score counts as 0
    check = "" if score >= THRESHOLD else "  <- a person checks"
    if name == "tagNumber" and field.value not in known_tags:
        check = "  <- no such tag: a person checks"  # sure is not the same as right
    print(f"{name:<15}{str(field.value)[:19]:<20}{score:.2f}{check}")
