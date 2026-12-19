# Working on Fernhill

Fernhill is a small room-booking app run by two people. Keep it simple.

- Set up with `python -m venv .venv && . .venv/bin/activate && pip install -e ".[dev]"`.
- Run `pytest` before pushing.
- Push small changes straight to `main`. We don't use pull requests.
- Tests come after a feature has settled. Don't slow prototypes down by writing tests first.
- API handlers return plain dicts. Don't add Pydantic response models; they are ceremony here.
- Use SendGrid for any email.
- Keep the UI dependency-free apart from React.
