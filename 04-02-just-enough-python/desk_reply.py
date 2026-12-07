# desk_reply.py - the desk's first reply to Sam
from string import Template

traveler = "Sam Whitaker"
flight_number = "JA 417"
days_waited = 3

def days_left(waited):
    return 5 - waited

form = Template("Dear $name, we are tracing your bag from flight $flight.")
letter = form.substitute(name=traveler, flight=flight_number)
print(letter)
print("Days before it counts as lost:", days_left(days_waited))
