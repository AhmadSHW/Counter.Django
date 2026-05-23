# Counter

A Django web application that tracks the number of times the root route (`/`) has been visited using Django sessions.

## Features

- Displays how many times the client has visited the site
- Tracks visit count using Django's session framework
- `/destroy_session` route clears the session and redirects to the root
- Reset button on the main page to clear the session
- `+2` button that increments the counter by 2
- Displays both the visit count and the current counter value separately

## Routes

| Route | Description |
|-------|-------------|
| `/` | Home page — displays and increments the counter |
| `/destroy_session/` | Clears the session and redirects to `/` |
| `/add_two/` | Increments the counter by 2 and redirects to `/` |

## Project Structure

```
counter/
├── counter/
│   ├── settings.py
│   └── urls.py
└── main/
    ├── views.py
    └── templates/
        └── index.html
```

## Technologies Used

- Python 3.13
- Django 6.0