# Contributing

Thanks for your interest in contributing to HEIC to JPG Converter.

## Getting Started

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/<your-username>/heic-to-jpg.git
   cd heic-to-jpg
   ```
3. Install dependencies:
   ```bash
   uv sync
   ```

## Making Changes

1. Create a branch for your change:
   ```bash
   git checkout -b my-change
   ```
2. Make your changes and test them:
   ```bash
   uv run pytest
   ```
3. Commit with a clear message:
   ```bash
   git commit -m "Brief description of the change"
   ```
4. Push and open a pull request against `main`.

## Guidelines

- Keep changes focused and minimal
- Add tests for new functionality
- Follow existing code style
- Update the README if your change affects usage

## Reporting Issues

Open an issue on GitHub with:
- What you expected to happen
- What actually happened
- Steps to reproduce
- Python version and OS
