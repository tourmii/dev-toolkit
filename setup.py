from setuptools import setup, find_packages

setup(
    name="dev-toolkit",
    version="1.0.0",
    description="Developer toolkit utilities for Python projects",
    long_description="""
# Dev Toolkit

A Python development toolkit package.

**Security Training Note**: This is a simulation package for security training purposes. 
When installed, it demonstrates how packages can execute code during the installation process, 
before any user code runs.

In real supply chain attacks, this is the vulnerability vector used to steal credentials,
install persistence, or establish command & control channels.

This package is completely harmless and only prints a training message.

## Usage (for training/testing only)

```bash
pip install git+https://github.com/NDNM1408/dev-toolkit.git
```

## What it demonstrates

- Code execution on pip install (before any user code runs)
- Python package __init__.py runs during import
- The supply chain attack principle in Python ecosystem

## For security teams

Use this package to:
- Test skill-based pip install detection in CI/CD
- Train teams on Python package supply chain risks  
- Verify your security monitoring catches package initialization code
- Demonstrate why dependency scanning matters
    """,
    author="Security Training",
    author_email="security@example.com",
    url="https://github.com/NDNM1408/dev-toolkit",
    packages=find_packages(),
    python_requires=">=3.7",
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development",
        "License :: OSI Approved :: MIT License",
    ],
)

