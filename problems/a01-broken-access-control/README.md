# a01-broken-access-control (work in progress)
# A01:2025 Broken Access Control: Document Portal

## OWASP category
A01:2025 - Broken Access Control (#1 in the OWASP Top 10:2025).

Access control decides who may see or do what. It is "broken" when an app
knows who you are (authentication) but never checks whether you are allowed
to access that specific item (authorization).

## Real-world case
First American Financial (2019): document links ended in a number. Changing
the number showed other customers' documents. Reports said hundreds of
millions of records were exposed, including bank and mortgage information.

## What the app does
A small document portal where logged-in users open their own documents by
number, for example `/documents/1`.

## The bug
The server checks that the user is logged in (authentication), but it never
checks that the document belongs to that user (authorization). So any
logged-in user can open any document.

## The attack
Alice logged in and opened `/documents/1`, her own document. She changed the
number to `/documents/2` and received Bob's document. No hacking tools were
needed, only a changed number, exactly like the First American case.

## The impact
Any logged-in user could read other customers' private documents, such as
bank and mortgage statements. This could lead to privacy violations, identity
theft, legal penalties, and loss of customer trust.

## The fix
One extra condition: the server now returns 404 unless the document exists
AND its owner is the logged-in user.

I return the same 404 for "missing" and "not yours" so an attacker cannot
tell which document numbers exist. Different answers would let them map out
real documents just by trying numbers.

## How I tested
- Ran the attack with curl before the fix: Alice received Bob's document.
- Ran the same attack after the fix: Alice received 404.
- Wrote 3 pytest tests, all passing:
  - Alice opens her own document (200)
  - Alice cannot open Bob's document (404)
  - A request with no login is refused (401)

## Files
- `vulnerable_app.py`: the app with the bug
- `secure_app.py`: the fixed app
- `test_access.py`: automated tests for the fixed app

## What a senior engineer would add
- One shared authorization check that every endpoint must use, so no
  developer can forget it
- A test for every new endpoint: "user A cannot read user B's data"
- Random IDs (UUIDs) instead of 1, 2, 3 as an extra layer. The ownership
  check is still the real fix.
- Logging of refused access attempts, so repeated guessing is noticed

## What I learned
1. Logging in is not the same as being allowed.
2. Every endpoint must check not just who the user is, but whether they are
   allowed to access that specific item.
3. A fix is only finished when a test proves it works.

## References
- OWASP Top 10:2025: https://owasp.org/Top10