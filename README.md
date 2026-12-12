# Security audit: cookiecutter-flask/cookiecutter-flask

Date: 2026-12-12 | Auditor: [mutsuumii](https://github.com/mutsuumii)

## Summary

Found 10 issue(s): 10 high.

## Findings

### 1. [HIGH] Hardcoded credentials

**CWE-798** | `{{cookiecutter.app_name}}/tests/test_forms.py` line 16

Credentials hardcoded in source. Anyone with repo access can extract them.

```
password="example",
```

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
---

### 2. [HIGH] Hardcoded credentials

**CWE-798** | `{{cookiecutter.app_name}}/tests/test_forms.py` line 26

Credentials hardcoded in source. Anyone with repo access can extract them.

```
username="unique", email=user.email, password="example", confirm="example"
```

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
---

### 3. [HIGH] Hardcoded credentials

**CWE-798** | `{{cookiecutter.app_name}}/tests/test_forms.py` line 37

Credentials hardcoded in source. Anyone with repo access can extract them.

```
password="example",
```

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
---

### 4. [HIGH] Hardcoded credentials

**CWE-798** | `{{cookiecutter.app_name}}/tests/test_forms.py` line 49

Credentials hardcoded in source. Anyone with repo access can extract them.

```
form = LoginForm(username=user.username, password="myprecious")
```

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
---

### 5. [HIGH] Hardcoded credentials

**CWE-798** | `{{cookiecutter.app_name}}/tests/test_forms.py` line 55

Credentials hardcoded in source. Anyone with repo access can extract them.

```
form = LoginForm(username="unknown", password="example")
```

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
---

### 6. [HIGH] Hardcoded credentials

**CWE-798** | `{{cookiecutter.app_name}}/tests/test_forms.py` line 63

Credentials hardcoded in source. Anyone with repo access can extract them.

```
form = LoginForm(username=user.username, password="wrongpassword")
```

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
---

### 7. [HIGH] Hardcoded credentials

**CWE-798** | `{{cookiecutter.app_name}}/tests/test_forms.py` line 72

Credentials hardcoded in source. Anyone with repo access can extract them.

```
form = LoginForm(username=user.username, password="myprecious")
```

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
---

### 8. [HIGH] Hardcoded credentials

**CWE-798** | `{{cookiecutter.app_name}}/tests/test_models.py` line 39

Credentials hardcoded in source. Anyone with repo access can extract them.

```
user = UserFactory(password="myprecious")
```

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
---

### 9. [HIGH] Hardcoded credentials

**CWE-798** | `{{cookiecutter.app_name}}/tests/test_models.py` line 50

Credentials hardcoded in source. Anyone with repo access can extract them.

```
user = User.create(username="foo", email="foo@bar.com", password="foobarbaz123")
```

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
---

### 10. [HIGH] Hardcoded credentials

**CWE-798** | `{{cookiecutter.app_name}}/tests/conftest.py` line 51

Credentials hardcoded in source. Anyone with repo access can extract them.

```
user = UserFactory(password="myprecious")
```

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
---
