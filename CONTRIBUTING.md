# Contributing to Funcle 4x4

Thank you for your interest in contributing to the Funcle 4x4 project! This document provides guidelines and instructions for contributing.

## Code of Conduct

We are committed to providing a welcoming and inspiring community for all. Please read and adhere to our [Code of Conduct](CODE_OF_CONDUCT.md).

## Getting Started

### Prerequisites
- Python 3.13+
- Django 4.2+
- PostgreSQL or SQLite
- Git

### Local Development Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/funcle21/funcle-4x4.git
   cd funcle-4x4
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run development server**
   ```bash
   python manage.py runserver
   ```

Visit `http://localhost:8000` in your browser.

## Development Workflow

### 1. Create a Feature Branch
```bash
git checkout -b feature/your-feature-name
# or for bug fixes:
git checkout -b bugfix/issue-description
```

### 2. Make Your Changes
- Write clear, documented code
- Follow PEP 8 style guide
- Add docstrings to functions and classes
- Write tests for new features

### 3. Test Your Changes
```bash
# Run all tests
python manage.py test

# Run tests for specific app
python manage.py test apps.products

# Check code coverage
pytest --cov=apps
```

### 4. Commit Your Changes
```bash
git add .
git commit -m "Add: Description of your changes

- Additional context if needed
- Bullet points for clarity
"
```

**Commit Message Format:**
- `Add:` for new features
- `Fix:` for bug fixes
- `Refactor:` for code improvements
- `Docs:` for documentation changes
- `Test:` for test additions
- `Style:` for formatting/style changes

### 5. Push and Create a Pull Request
```bash
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub with:
- Clear title and description
- Link to related issues (if any)
- Screenshots for UI changes
- Testing instructions

## Coding Standards

### Python Code Style
- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use meaningful variable and function names
- Write docstrings for all modules, classes, and functions
- Maximum line length: 100 characters

### Django Conventions
- Models in `models.py`
- Views in `views.py`
- Forms in `forms.py`
- URLs in `urls.py`
- Use class-based views when possible

### HTML/CSS Standards
- Use semantic HTML5 elements
- Follow BEM (Block Element Modifier) for CSS classes
- Keep CSS organized and avoid duplicates
- Test responsive design (mobile, tablet, desktop)

### Git Commit Standards
- Write meaningful commit messages
- Use present tense ("Add feature" not "Added feature")
- Keep commits focused and logical
- Reference issues when applicable: "Fix #123"

## Project Structure
```
funcle-4x4/
├── apps/                      # Django applications
│   ├── contact/              # Contact & quote forms
│   ├── core/                 # Homepage & main pages
│   └── products/             # Product catalog system
├── funcle_4x4/               # Django project settings
├── templates/                # HTML templates
├── static/                   # CSS, JS, images
├── manage.py                 # Django management
├── requirements.txt          # Dependencies
└── README.md                 # Documentation
```

## Testing Guidelines

- Write tests for all new features
- Maintain test coverage above 80%
- Use Django's `TestCase` class
- Test both happy path and error cases
- Mock external services

### Running Tests
```bash
# All tests
python manage.py test

# Specific app
python manage.py test apps.products

# With verbosity
python manage.py test --verbosity 2

# Coverage report
pytest --cov=apps --cov-report=html
```

## Database Migrations

- Never commit database migrations that aren't tested
- Always create migrations for model changes
- Write descriptive migration names
- Test migrations on a fresh database

```bash
# Create migration
python manage.py makemigrations

# Check migration SQL
python manage.py sqlmigrate apps.products 0001

# Apply migration
python manage.py migrate
```

## Reporting Issues

When reporting bugs, please include:
- Description of the issue
- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment details (OS, Python version, Django version)
- Screenshots if applicable

## Feature Requests

For feature requests, please:
- Describe the feature clearly
- Explain the use case
- Provide examples if possible
- Discuss implementation approach if you have ideas

## Pull Request Process

1. Update documentation and README if needed
2. Add/update tests for your changes
3. Ensure all tests pass locally
4. Request review from maintainers
5. Address review comments promptly
6. Squash commits if requested
7. Wait for approval before merging

## Code Review

- Be respectful and constructive
- Focus on code, not the person
- Suggest improvements, don't demand
- Ask questions for clarity
- Acknowledge good ideas

## Documentation

- Update README.md for major changes
- Add docstrings to all functions
- Comment complex logic
- Update CHANGELOG if applicable
- Include examples for new features

## Questions?

- Open an issue for questions
- Check existing issues and discussions
- Review project documentation
- Contact: ondicho.jonathan21@students.dkut.ac.ke

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to Funcle 4x4! 🎉
