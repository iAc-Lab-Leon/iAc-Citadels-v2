# Contributing to iAc Citadels v2.0

Thank you for your interest in contributing to iAc Citadels! This document provides guidelines for contributing to the project.

## 🤝 How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- System information (OS, Python version, etc.)
- Relevant logs or error messages

### Suggesting Enhancements

We welcome feature requests! Please include:
- Clear description of the feature
- Use case and benefits
- Possible implementation approach
- Any relevant examples

### Pull Requests

1. **Fork the repository**
   ```bash
   gh repo fork iAc-Lab-Leon/iAc-Citadels-v2
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Follow the coding standards
   - Add tests if applicable
   - Update documentation

4. **Commit your changes**
   ```bash
   git commit -m "feat: add your feature description"
   ```

5. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Create a Pull Request**
   - Provide clear description
   - Reference related issues
   - Ensure CI passes

## 📝 Coding Standards

### Python Code Style

- Follow PEP 8
- Use type hints
- Write docstrings for functions and classes
- Keep functions focused and small
- Use meaningful variable names

Example:
```python
def process_xml_file(file_path: str) -> Dict[str, Any]:
    """
    Process an XML file and return parsed data.
    
    Args:
        file_path: Path to the XML file
        
    Returns:
        Dictionary containing parsed XML data
        
    Raises:
        FileNotFoundError: If file doesn't exist
        XMLParseError: If XML is malformed
    """
    # Implementation
    pass
```

### Shell Scripts

- Use `#!/bin/bash` shebang
- Add comments for complex logic
- Check exit codes
- Use `set -e` for error handling

### Documentation

- Keep README.md up to date
- Document new features in CHANGELOG.md
- Add inline comments for complex logic
- Update API documentation

## 🧪 Testing

### Running Tests

```bash
# Run all tests
python -m pytest

# Run specific test file
python -m pytest tests/test_xml_processor.py

# Run with coverage
python -m pytest --cov=modules
```

### Writing Tests

- Write tests for new features
- Ensure tests are isolated
- Use descriptive test names
- Mock external dependencies

Example:
```python
def test_xml_processor_handles_valid_file():
    """Test that XML processor correctly parses valid XML."""
    processor = XMLProcessor()
    result = processor.process("test_data/valid.xml")
    assert result["status"] == "success"
```

## 📦 Project Structure

```
iAc-Citadels-v2/
├── modules/              # Processing modules
├── scripts/              # Management scripts
├── config/               # Configuration files
├── docs/                 # Additional documentation
├── tests/                # Test files
├── install.sh            # Installation script
└── README.md             # Main documentation
```

## 🔄 Development Workflow

1. **Setup development environment**
   ```bash
   git clone https://github.com/YOUR_USERNAME/iAc-Citadels-v2.git
   cd iAc-Citadels-v2
   ./install.sh
   ```

2. **Create feature branch**
   ```bash
   git checkout -b feature/my-feature
   ```

3. **Make changes and test**
   ```bash
   # Make your changes
   # Run tests
   python -m pytest
   ```

4. **Commit with conventional commits**
   ```bash
   git commit -m "feat: add new feature"
   git commit -m "fix: resolve bug in XML processor"
   git commit -m "docs: update README"
   ```

5. **Push and create PR**
   ```bash
   git push origin feature/my-feature
   gh pr create
   ```

## 📋 Commit Message Guidelines

Use conventional commits format:

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `style:` Code style changes (formatting, etc.)
- `refactor:` Code refactoring
- `test:` Adding or updating tests
- `chore:` Maintenance tasks

Examples:
```
feat: add RSS feed processor
fix: resolve XML parsing error for large files
docs: update installation instructions
refactor: simplify orchestration logic
```

## 🐛 Debugging

### Enable Debug Logging

```bash
export IAC_DEBUG=1
./launch.sh
```

### View Logs

```bash
tail -f data/Citadel0_Master/logs/*.log
```

### Common Issues

1. **Import errors**: Check Python path and dependencies
2. **Permission errors**: Ensure scripts are executable
3. **Port conflicts**: Check if ports 4000-4002 are available

## 🔐 Security

### Reporting Security Issues

Please report security vulnerabilities privately:
- Email: iac-lab-leon@github.com
- Do not create public issues for security problems

### Security Best Practices

- Never commit credentials or API keys
- Use environment variables for sensitive data
- Validate all user inputs
- Keep dependencies updated

## 📚 Resources

### Documentation

- [README.md](README.md) - Main documentation
- [QUICKSTART.md](QUICKSTART.md) - Quick start guide
- [CHANGELOG.md](CHANGELOG.md) - Version history
- [FEATURES.md](FEATURES.md) - Feature overview

### External Resources

- [Python Style Guide (PEP 8)](https://pep8.org/)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [GitHub Flow](https://guides.github.com/introduction/flow/)

## 🎯 Areas for Contribution

We especially welcome contributions in these areas:

### High Priority
- [ ] Additional data format processors (JSON, Parquet, Avro)
- [ ] Performance optimizations
- [ ] Test coverage improvements
- [ ] Documentation enhancements

### Medium Priority
- [ ] Web dashboard UI
- [ ] Additional external integrations
- [ ] CI/CD pipeline setup
- [ ] Docker optimization

### Low Priority
- [ ] Additional examples
- [ ] Internationalization
- [ ] Mobile app integration
- [ ] Cloud deployment guides

## ✅ Checklist for Pull Requests

Before submitting a PR, ensure:

- [ ] Code follows project style guidelines
- [ ] Tests are added/updated and passing
- [ ] Documentation is updated
- [ ] Commit messages follow conventions
- [ ] Branch is up to date with main
- [ ] No merge conflicts
- [ ] PR description is clear and complete

## 🙏 Thank You!

Your contributions make iAc Citadels better for everyone. We appreciate your time and effort!

## 📞 Questions?

If you have questions:
- Open a discussion on GitHub
- Check existing issues and PRs
- Review the documentation

---

**Happy Contributing!** 🚀

**Project**: iAc Citadels v2.0  
**Maintainer**: iAc-Lab-Leon  
**License**: MIT
