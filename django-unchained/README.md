# Django Unchained - Bounty Board API

## Frontier Picked: Bounty Board

A Wild West bounty office system where outlaws are posted on the board with a reward for whoever brings them in.

## Setup

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | `/api/auth/register/` | Register a new user |
| POST | `/api/auth/login/` | Get JWT access + refresh tokens |
| POST | `/api/auth/refresh/` | Refresh an access token |
| GET | `/api/bounties/` | List user's bounties |
| POST | `/api/bounties/` | Create a new bounty |
| GET | `/api/bounties/<id>/` | Retrieve a bounty |
| PUT/PATCH | `/api/bounties/<id>/` | Update a bounty |
| DELETE | `/api/bounties/<id>/` | Delete a bounty |

## Bounty Object

```json
{
  "id": 1,
  "target_name": "Billy the Kid",
  "reward": "5000.00",
  "status": "wanted",
  "owner": "sheriff"
}
```

## Authentication

Uses JWT via `djangorestframework-simplejwt`. Include `Authorization: Bearer <token>` header for authenticated requests.
