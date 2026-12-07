open_reports = 312
people_on_desk = 2

def reports_per_person(reports, people):
    return reports // people

share = reports_per_person(open_reports, people_on_desk)
print("Reports for each person:", share)
