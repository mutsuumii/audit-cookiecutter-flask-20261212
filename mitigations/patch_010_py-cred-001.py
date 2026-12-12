# Hardcoded credentials
# CWE-798 | Severity: HIGH
# File: {{cookiecutter.app_name}}/tests/conftest.py line 51

**Risk:** Credentials hardcoded in source. Anyone with repo access can extract them.

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
