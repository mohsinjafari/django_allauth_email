# Django allauth signup with email verification

A small Django 5.2 example project demonstrating how to use django-allauth to register users via email with mandatory email verification. The project uses the console email backend for development and includes simple `accounts` and `myapp` apps with templates.

## What this repository contains

- A minimal Django site configured for email-based signups using `django-allauth`.
- `accounts/` — custom account-related views and templates.
- `myapp/` — example app (small demo views).
- `templates/` and `templates/account/` — templates for login, signup and password flows.
- `static/` — bundled Bootstrap files used by templates.
- `config/settings.py` — key configuration to check (email backend, allauth settings, static dirs).

## Key settings

- Django: 5.2.8 (from `requirements.txt`)
- Email backend: `django.core.mail.backends.console.EmailBackend` (prints emails to console)
- Authentication backends: Django `ModelBackend` and `allauth.account.auth_backends.AuthenticationBackend`
- Account settings in `config/settings.py`:
  - `ACCOUNT_LOGIN_METHOD = ["email"]` — login via email
  - `ACCOUNT_EMAIL_VERIFICATION = "mandatory"` — email verification required before login
  - `ACCOUNT_LOGIN_ON_EMAIL_CONFIRMATION = True` — auto-login after confirming email
  - `ACCOUNT_SIGNUP_FIELDS` lists required signup fields

## Quick start (development)

1. Create and activate a virtual environment (recommended):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
python -m pip install --upgrade pip; pip install -r requirements.txt
```

3. Apply migrations and create a superuser (optional):

```powershell
python manage.py migrate
python manage.py createsuperuser
```

4. Run the development server:

```powershell
python manage.py runserver
```

5. Open `http://127.0.0.1:8000/` in your browser. Use the signup flow under `/accounts/signup/` — verification emails will be printed to the console.

Authentication flows available
------------------------------

This project includes the common authentication flows using `django-allauth` and the provided templates:

- Login: `/accounts/login/` (or the link labelled "Log in" in the UI).
- Signup: `/accounts/signup/` — email is required and a confirmation link is sent.
- Password change: `/accounts/password/change/` — available to authenticated users.
- Password reset (forgot password): `/accounts/password/reset/` — sends a reset email with a link to reset the password.

All outgoing emails (signup confirmation and password reset emails) are printed to the development console because `EMAIL_BACKEND` is set to Django's console backend by default. Copy the confirmation or reset URL from the console output and open it in the browser to complete the flow.

## Testing email flow

Since the project uses Django's console email backend by default, all verification emails are printed to the terminal where you started `runserver`. Copy the confirmation URL from the console output into your browser to confirm the account.