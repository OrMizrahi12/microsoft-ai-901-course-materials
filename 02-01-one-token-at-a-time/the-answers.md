# The answers desk-chat gave in the lesson

Sam's question, sent word for word to desk-chat in the playground, each time in a new chat, with the playground's default instruction ("You are an AI assistant that helps people find information.") and no tools attached:

> My bag did not arrive on flight 417 on Friday evening. Where is it, and what can I buy until it comes?

Here is what came back each time. Compare the first sentences, then look at where each answer goes next. Nothing was looked up: desk-chat wrote every word.

## First chat

Under the answer: 3s, 309t (tokens in and out together).

```text
I'm sorry to hear that your bag did not arrive on flight 417. To help you locate your bag, I recommend taking the following steps:

Contact the airline's baggage service: Reach out to the airline you flew with, either at the airport baggage office or through their customer service. Provide them with your flight details and baggage claim number if you have it.

File a missing baggage report: This will officially notify the airline of your missing bag and start the search process.

Check for updates: Some airlines have online tracking systems for delayed or lost baggage.

Regarding what you can buy until your bag arrives:

Most airlines provide a baggage delay allowance or reimbursement for essential items. This typically includes toiletries, basic clothing, and necessary medications.

Keep receipts of any purchases you make for essentials, as you may be reimbursed later.

If you need suggestions for essentials to buy, consider items like:

Toothbrush and toothpaste

Travel-sized toiletries (shampoo, soap, deodorant)

A change of clothes (underwear, socks, shirt)

Any necessary medications

If you provide me with the airline name or airport, I can help you find their specific baggage policies or contact info.
```

## Second chat

Under the answer: 2s, 282t (tokens in and out together).

```text
I'm sorry to hear your bag did not arrive on flight 417. Unfortunately, I don't have access to specific baggage tracking information. Here are some steps you can take to locate your bag and suggestions on what to buy in the meantime:

Contact the airline: Reach out to the airline you flew with and report your missing baggage. They usually have a baggage tracing system and can give updates on its whereabouts.

File a report: Ensure you've filed a Property Irregularity Report (PIR) at the airport or online. This report is essential for tracking and any compensation claims.

Track online: Some airlines offer online baggage tracking using your reference number.

Essentials to buy: Depending on how long you expect the delay to be, consider purchasing:

Basic clothing items (underwear, socks, a change of clothes)
Toiletries (toothbrush, toothpaste, deodorant, shampoo, soap)
Chargers or electronics you need
Any medications you require

If you provide the airline name or airport, I can help find specific contact details and recommendations for essential purchases near your location.
```

## Third chat

Under the answer: 1s, 243t (tokens in and out together).

```text
I'm sorry to hear that your bag didn't arrive with you. Unfortunately, I don't have access to specific airline or airport baggage tracking systems to locate your bag directly.

Here are some steps you can take to find your bag:

Contact the airline you flew with and provide them your baggage claim reference or flight details. They can help track your luggage.
Visit the airline's baggage services counter at the airport if you're still there.
Check the airline's website for their lost baggage procedures and updates.

In the meantime, most airlines offer compensation or reimbursement for essential items you need to buy while your bag is delayed, such as toiletries, a change of clothes, and basic necessities. Make sure to:

Keep all receipts for items purchased.
Ask the airline about their policy on reimbursing delayed baggage essentials.

If you tell me which country or airline you are flying with, I can provide more specific advice on what you can buy and how to claim expenses.
```

## Fourth chat (the one we watched arrive)

Under the answer: 2s, 236t (tokens in and out together).

```text
I'm sorry to hear that your bag did not arrive on flight 417. To help you find your bag, please provide the following information:

Your full name
Flight details (departure and arrival airports, date and time of flight)
Bag description (size, color, brand, and any distinctive features)
Baggage claim or reference number, if you have one

In the meantime, here are some common items you may want to buy to cover your basic needs until your bag is returned:

Essential clothing (underwear, socks, a change of clothes)
Toiletries (toothbrush, toothpaste, deodorant, travel-sized shampoo)
Any medications or personal care items you need daily

Also, check with your airline's baggage service desk or customer service as they typically offer assistance, including reimbursement or emergency kits for delayed luggage. Let me know if you need help with airline contact information or more guidance!
```

## What to notice

- The first sentences differ in small words: "that" comes and goes, "did not" becomes "didn't", "flight 417" becomes "with you".
- The second sentences part ways: the first and fourth answers go on with "To help you...", the second with "Unfortunately, I don't have access...".
- The third answer says most airlines pay for essential items. desk-chat had no tools and none of the airline's rules, so that is a claim it wrote, not one it read.
