# appsec-prep
Hands-on AppSec practice mapped to the OWASP Top 10:2025, with vulnerable code, fixes, and write-ups.
# AppSec Prep

Hands-on practice in application security, mapped to the OWASP Top 10:2025.

Each folder in `problems/` is one real-world security problem and contains:
- the vulnerable code or scenario
- how it can be exploited (safely, on my own test data)
- the fix
- what I learned and what a senior engineer would do to prevent it across a whole codebase

# OWASP List 
 # AppSec Cheat Sheet

## A01 Broken Access Control
- Remember: Logged in does not mean allowed
- Picture: hotel key card that opens room 2
- Case: First American (2019), change a number in the link
- Bug: server checks login but not ownership
- Fix: check owner on the server, return 404 for missing and not yours
- Proof: test where user A requests user B's data and is refused

## A02 Security Misconfiguration
- Remember: Secure code can still be unsafe if the setup is wrong
- Picture: strong lock, key under the doormat
- Case: Uber (2016), keys found in a repository
- Bugs: secrets in code, default login, verbose errors
- Fix: secrets in environment, no defaults, generic errors with details in logs
- Proof: grep finds no secrets, default login refused, errors leak nothing

## My routine for any problem
1. What rule was missing?
2. Where must it live?
3. How do I prove it works?