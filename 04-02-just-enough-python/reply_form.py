from string import Template

form = Template("Dear $name, we are tracing your bag from flight $flight.")
letter = form.substitute(name="Sam Whitaker", flight="JA 417")
print(letter)
print(form.template)
