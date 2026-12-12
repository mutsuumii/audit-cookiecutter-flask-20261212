# Hardcoded credentials
# CWE-798 | Severity: HIGH
# File: {{cookiecutter.app_name}}/tests/test_models.py line 50

**Risk:** Credentials hardcoded in source. Anyone with repo access can extract them.

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
