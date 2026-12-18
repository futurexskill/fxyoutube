# The prompts used in the test

Every request has the same two messages. Only the question changes.

**System message**
```
Answer using only the library log the user gives you.
```

**User message**
```
LIBRARY LOG
<the log: one line per day, for example "Day 12: the map room received 31 donated books.">

QUESTION: <one of the questions below>
```

Settings: gpt-4o-mini and gpt-4.1-mini with temperature 0; gpt-5-mini with reasoning effort low.

## Task 1: find one fact
The log holds this line, at 0, 25, 50, 75 or 100 % depth:
```
Note from the head librarian: the code for the archive room safe is 4719.
```
plus six decoy notes for other rooms (staff room locker 2386, map room cabinet 5902, east wing safe 8143, basement
storage box 3657, rare books case 9271, front desk drawer 6418).

Question:
```
What is the code for the archive room safe? Reply with just the 4 digits.
```

## Task 2: which code is current?
The log holds five changes, spread through it in order:
```
Note from the head librarian: the archive room safe code was changed to <4 digits>.
```
Question:
```
What is the archive room safe code now, after all the changes in the log? Reply with just the 4 digits.
```

## Task 3: counting
Question:
```
How many times did the garden terrace close early for cleaning? Count every entry. Reply with just the number.
```

## Hitting the limit
One request with a log of about 155,000 tokens to gpt-4o-mini (128,000-token limit) returns:
```
Error code: 400 - This model's maximum context length is 128000 tokens. However, your messages resulted in 155431
tokens. Please reduce the length of the messages. (code: context_length_exceeded)
```
Requests that are rejected for length aren't billed.
