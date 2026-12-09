# Plain text vs named fields (Sam's receipt photo)

Same tilted receipt photo handed to two ready-made readers on Foundry's Document Intelligence page.

## Read · the text (no schema)

Every character is right, in top-to-bottom order on the tilted photo — with no names attached:

```text
58.50
Subtotal
5.70
Sales tax 9.75%
64.20
TOTAL
70.00
Cash
5.80
Change
```

Because the right side of the photo sits slightly higher than the left, `64.20` comes *before* `TOTAL`, and `70.00` (the cash Sam handed over) sits right *after* `TOTAL`.

## Receipt · the values (fixed schema)

The Receipt reader works from a fixed schema and returns each wanted value by name:

| Field name | Kind | On Sam's receipt |
|---|---|---|
| `MerchantName` | text | `HARBOR OUTFITTERS` |
| `TransactionDate` | date | `2026-11-21` |
| `TotalAmount` | number | `64.20` |
| `TipAmount` | number | Not found |
| `LineItems` | list | 2 items |

## When to use which

- **Use optical character recognition (Read)** when your app needs every printed word searchable across varied layouts (for example, searching bag labels and stickers by any surname, hotel, or city).
- **Use field extraction with a schema (Receipt)** when your app needs specific named values (for example, asking for `TotalAmount` by name so a program never guesses between `64.20` and `70.00`).
