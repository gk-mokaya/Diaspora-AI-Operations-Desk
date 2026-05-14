# Vunoh Diaspora AI Operations Desk

AI-powered diaspora workflow, risk intelligence, and task orchestration platform for Kenyans living abroad.

## What it does

- Accepts a plain-English request from a customer
- Extracts intent and key entities
- Calculates a deterministic risk score
- Generates workflow steps
- Assigns the request to the right team
- Produces WhatsApp, email, and SMS confirmations
- Stores full task history in the database
- Displays everything in a dashboard and task detail view
- Supports email-based registration, login, logout, profile editing, and password change

## Tech Stack

- Django 5.2
- HTML, CSS, vanilla JavaScript
- SQLite for local development

## Project Structure

- `config/` - Django project settings and routing
- `apps/tasks/` - task models, APIs, orchestration, and admin setup
- `apps/ai_engine/` - request extraction logic
- `apps/risk_engine/` - deterministic risk scoring
- `apps/assignments/` - team assignment rules
- `apps/workflows/` - workflow step generation
- `apps/messaging/` - WhatsApp, email, and SMS generation
- `apps/dashboard/` - dashboard and task detail pages
- `templates/` - shared Django templates
- `static/` - CSS and JavaScript assets
- `sql_dump/` - SQL dump required for submission

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run migrations:

```bash
python manage.py migrate
```

4. Seed demo data:

```bash
python manage.py seed_demo_data --reset
```

5. Run the development server:

```bash
python manage.py runserver
```

6. Create a local demo auth user if you want immediate admin access:

```bash
python manage.py seed_demo_user
```

## Optional AI Configuration

If you want the extraction layer to call a real LLM, set:

- `LLM_PROVIDER=openai_compatible`
- `LLM_API_URL`
- `LLM_API_KEY`
- `LLM_MODEL`

If those variables are not set, the app uses deterministic fallback logic so it still works locally.

## Deployment

This project includes deployment files for Render:

- `Procfile`
- `runtime.txt`
- `render.yaml`
- `.env.example`

For production, connect a Postgres database through `DATABASE_URL` and set `DJANGO_DEBUG=0`.

## Key URLs

- `/auth/register/` - register a customer account
- `/auth/login/` - email/password login
- `/auth/profile/` - profile and password links
- `/auth/password-change/` - change password
- `/auth/invitations/` - admin invitation screen for operator/manager accounts
- `/` - dashboard
- `/tasks/<task_id>/` - task detail page
- `/api/tasks/create/` - create a new task
- `/api/tasks/` - list tasks
- `/api/tasks/<task_id>/` - fetch one task
- `/api/tasks/<task_id>/status/` - update status
- `/api/dashboard/analytics/` - dashboard analytics

## Verification

Run the built-in checks and tests with:

```bash
python manage.py check
python manage.py test
```

## Demo credentials

After running `python manage.py seed_demo_user`, you can log in with:

- Customer: `customer@vunoh.com` / `Customer@1234`
- Operator: `operator@vunoh.com` / `Operator@1234`
- Manager/Admin: `demo@vunoh.com` / `Demo@1234`

## Elevated accounts

- Operator and manager accounts are created only through admin invitations.
- Admins can send invitations from `/auth/invitations/`.
- The invitation email contains a one-time link that lets the recipient set their password and activate the account.

## Decisions I made and why

### AI tools used

- I used ChatGPT to help shape the product scope and keep the build aligned with the brief.
- I used it to compare app ideas and settle on one product direction.

### System prompt and extraction design

- I kept AI responsibilities narrow: intent extraction, entity extraction, step generation, and message generation.
- I excluded risk scoring from AI so the backend can explain the logic clearly and keep it stable.
- I used structured JSON-style output ideas so the app can stay parseable and predictable.

### A decision I overrode

- Instead of letting AI decide the risk score, I implemented deterministic Python rules.
- That makes the score easier to defend in the interview and more reliable for the demo.

### Something that did not work at first

- The first intent detection pass misclassified a money transfer request as a service request.
- I fixed this by strengthening the keyword rules for send-money requests and re-testing the pipeline end to end.

## Demo data

The repository includes an SQL dump at `sql_dump/vunoh_dump.sql` with:

- schema
- sample tasks
- extracted entities
- workflow steps
- generated messages
- risk scores
- team assignments
