# Contributing to Restaurant Analysis Project

Thank you for your interest in contributing to this project! This document provides guidelines and information for contributors.

## 🤝 How to Contribute

### 🐛 Reporting Issues

- Use the [issue tracker](../../issues) for bug reports
- Provide clear, descriptive titles
- Include steps to reproduce the issue
- Add screenshots if applicable
- Specify the environment (OS, Python version, etc.)

### 💡 Feature Requests

- Open an issue with the "enhancement" label
- Describe the feature and its use case
- Explain why it would be valuable
- Consider providing implementation suggestions

### 🔧 Pull Requests

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. **Make your changes**
4. **Follow the coding standards** (see below)
5. **Test your changes**
6. **Commit your changes**
   ```bash
   git commit -m 'Add amazing feature'
   ```
7. **Push to the branch**
   ```bash
   git push origin feature/amazing-feature
   ```
8. **Open a Pull Request**

## 📋 Development Guidelines

### 🐍 Python Code Style

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) style guide
- Use [Black](https://black.readthedocs.io/) for code formatting
- Use meaningful variable and function names
- Add type hints for all functions
- Include docstrings for all modules, classes, and functions

### 📝 Documentation

- Update README.md if needed
- Add inline comments for complex logic
- Update docstrings for modified functions
- Include examples in docstrings

### 🧪 Testing

- Write unit tests for new functionality
- Ensure all tests pass before submitting
- Test edge cases and error conditions
- Maintain test coverage above 80%

## 🏗️ Project Structure

```
├── src/                    # Source code
│   ├── __init__.py
│   ├── sistema_recomendacion.py
│   └── utils.py
├── Avances/               # Jupyter notebooks
├── Documentacion/         # Documentation
├── Datos/                 # Data files (gitignored)
├── tests/                 # Unit tests
├── config.py              # Configuration
├── requirements.txt       # Dependencies
└── README.md             # Main documentation
```

## 🔄 Development Workflow

### Setting Up Development Environment

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd restaurant-analysis
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # or
   venv\Scripts\activate     # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   pip install -r requirements-dev.txt  # Development dependencies
   ```

4. **Set up pre-commit hooks**
   ```bash
   pre-commit install
   ```

### Code Review Process

- All PRs require at least one review
- Automated tests must pass
- Code coverage must not decrease
- Documentation must be updated if needed

## 📊 Code Quality Standards

### ✅ Requirements for Contributions

- [ ] Code follows PEP 8
- [ ] Functions have type hints
- [ ] Functions have docstrings
- [ ] Tests are included
- [ ] Documentation is updated
- [ ] No security vulnerabilities
- [ ] No hardcoded secrets

### 🔍 Code Review Checklist

- **Functionality**: Does the code work as intended?
- **Style**: Is the code readable and well-formatted?
- **Testing**: Are there adequate tests?
- **Documentation**: Is the code well-documented?
- **Performance**: Is the code efficient?
- **Security**: Are there any security concerns?

## 🏷️ Labels

- `bug`: Bug reports and fixes
- `enhancement`: New features and improvements
- `documentation`: Documentation changes
- `good first issue`: Good for newcomers
- `help wanted`: Needs community help

## 📧 Getting Help

- Create an issue for questions
- Check existing issues for answers
- Join discussions in issues and PRs
- Read the documentation first

## 🎉 Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- Project documentation

## 📜 Code of Conduct

This project follows the [Contributor Covenant Code of Conduct](https://www.contributor-covenant.org/). Please read and follow these guidelines to ensure a welcoming environment for all contributors.

---

Thank you for contributing to this project! Your efforts help make it better for everyone.
