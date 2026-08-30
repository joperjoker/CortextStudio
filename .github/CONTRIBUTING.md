# Contributing to Cortex Studio

Thank you for your interest in contributing to **Cortex Studio** ([joperjoker/CortextStudio](https://github.com/joperjoker/CortextStudio))!

## How to Contribute

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. **Commit your changes**
   ```bash
   git commit -m 'feat: add awesome new agent capability'
   ```
4. **Push to the branch**
   ```bash
   git push origin feature/amazing-feature
   ```
5. **Open a Pull Request**

## Code of Conduct

Please note that this project is released with a [Contributor Code of Conduct](https://www.contributor-covenant.org/version/2/1/code_of_conduct/). By contributing to this project, you agree to abide by its terms.

## Reporting Bugs & Verification

This project uses GitHub issues to track public bugs and features. Before submitting a PR, ensure all verification benchmark tests pass:
```powershell
python src/core/tools/build_knowledge_graph.py
python tests/evals/run_evals.py
python -m unittest discover -s tests
```

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
