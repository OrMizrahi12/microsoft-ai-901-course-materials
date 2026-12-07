# Answer check: `ines_reply.py`

Read `ines_reply.py` and predict all four lines before checking below.

## Expected output of `python ines_reply.py`

```text
Dear Inés Castillo, your bag from flight JA 451 comes first today.
traveler
Dear $name, your bag from flight $flight comes first today.
Days before it counts as lost: 4
```

## Why each line prints what it prints

1. `print(letter)` — Line 12 calls `form.substitute(name=traveler, flight=flight_number)`. Neither `traveler` nor `flight_number` is in quotes, so Python looks up both variables (`"Inés Castillo"` and `"JA 451"`) and fills the gaps.
2. `print("traveler")` — `"traveler"` is inside quotes, so Python prints those exact letters instead of looking up the variable.
3. `print(form.template)` — There are no brackets after `template`, so Python reads the template text that `form` holds, with `$name` and `$flight` still empty.
4. `print("Days before it counts as lost:", days_left(days_waited))` — `days_left(days_waited)` calls the function from line 8 with `1`, which hands back `5 - 1`, giving `4`.
