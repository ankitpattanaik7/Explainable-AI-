# Contributing

Thanks for your interest in contributing to this project! A few quick guidelines:

- Open an issue first to discuss larger changes before working on them.
- Fork the repository and create a feature branch (feature/your-feature or fix/issue-number).
- Keep changes small and focused. Add tests when applicable.
- Run the project's smoke test before opening a pull request:

```pwsh
& ".venv\Scripts\Activate.ps1"
& ".venv\Scripts\python.exe" -m pip install -r requirements.txt
& ".venv\Scripts\python.exe" ci_smoke_test.py
```

- Follow the existing code style. Prefer small, well-documented commits.

If you want help writing tests or setting up a development environment, open an issue and I'll help.
