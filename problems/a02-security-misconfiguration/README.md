# a02-security-misconfiguration (work in progress)
# A02:2025 Security Misconfiguration: Admin API

## OWASP category
A02:2025 - Security Misconfiguration (#2 in the OWASP Top 10:2025).

The code itself can be fine while the setup is unsafe: secrets in the
wrong place, default passwords, overly detailed errors, features left
open. It is like installing a strong lock and leaving the key under the
doormat.

## Real-world cases
- **Uber (2016):** attackers found cloud access keys stored in a private
  code repository and used them to download data on tens of millions of
  riders and drivers. No clever exploit was needed, only a secret in the
  wrong place.
- **Capital One (2019):** a misconfigured firewall let an attacker obtain
  cloud credentials and download data on roughly 100 million customers.
  The cause was a setting, not broken cryptography.

## What the app does
A small admin API with a login endpoint and an endpoint that simulates
a crash. All data is fake.

## The bugs (3 misconfigurations)
1. **Secrets in code:** `DB_PASSWORD` and `API_KEY` were written directly
   in the source file.
2. **Default credentials:** the admin login was `admin` / `admin`.
3. **Verbose errors:** when the app crashed, it returned the full stack
   trace to the user, including file paths, the Python version, and
   lines of source code.

## The attacks
- Logged in with `admin` / `admin` and got "welcome admin".
- Requested `/crash` and received file paths and source code.
- Ran `grep FAKE vulnerable_app.py` and found both secrets in seconds.

## The impact
Anyone who can read the code or its Git history gets the database
password and API key. Anyone can guess a default login. Detailed errors
show an attacker the framework, versions, and code structure, which
makes further attacks easier.

## The fixes
1. **Secrets come from environment variables**, never from the code. The
   app refuses to start if one is missing, so it never runs with an
   empty password.
2. **No default credentials.** The admin login is set outside the code
   and compared with `secrets.compare_digest`.
3. **Errors go to the server log.** The user only sees a generic message
   such as `Internal server error`. Normal errors like 404 still return
   their correct status.

## How to run the secure version
```bash
DB_PASSWORD="fake" API_KEY="fake" ADMIN_USER="my-admin" ADMIN_PASS="a-strong-fake-pass" \
  flask --app secure_app run
```

## How I tested
- Repeated all three attacks against the secure app: the default login
  returned 401, `/crash` returned only a generic message, and a search
  for secrets in the code found nothing.
- Confirmed the real admin can still log in.
- Wrote 5 pytest tests, all passing: default login refused, real login
  works, errors do not leak internals, 404 stays 404, and no secrets
  appear in the source.

## Files
- `vulnerable_app.py`: the app with the three misconfigurations
- `secure_app.py`: the fixed app
- `test_misconfig.py`: automated tests for the fixed app

## What a senior engineer would add
- A secrets manager (for example AWS Secrets Manager or HashiCorp Vault)
  instead of plain environment variables
- Secret scanning (for example gitleaks) as a pre-commit hook and in CI
- Rotation of any secret that was ever committed. Deleting the line is
  not enough, because Git history keeps it.
- Least privilege: each key can do only the one job it needs
- A production web server behind a reverse proxy. The development
  server still shows its software and version in the `Server` header.
- Hashed passwords and rate limiting on the login endpoint

## What I learned
1. Secure code can still be unsafe if the setup is wrong.
2. Secrets never belong in code, and a leaked secret must be rotated.
3. Users should see generic errors, and the details belong in logs.

## References
- OWASP Top 10:2025: https://owasp.org/Top10