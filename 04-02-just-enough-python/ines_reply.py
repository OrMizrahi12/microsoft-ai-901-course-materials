# ines_reply.py - read every line, say what it will print, then run it
from string import Template

traveler = "Inés Castillo"
flight_number = "JA 451"
days_waited = 1

def days_left(waited):
    return 5 - waited

form = Template("Dear $name, your bag from flight $flight comes first today.")
letter = form.substitute(name=traveler, flight=flight_number)
print(letter)
print("traveler")
print(form.template)
print("Days before it counts as lost:", days_left(days_waited))
