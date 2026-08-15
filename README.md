# RubbleRoute PostDisaster Robot Navigation

## Uncertainty-aware rubble navigation planner

Chooses robot inspection routes through uncertain debris while penalizing unstable terrain and preserving a return path.

```mermaid
flowchart LR
I[Field observations] --> E[Local decision engine] --> O[Prioritized output] --> H[Expert review]
```

## Run

```bash
python -m pip install -r requirements.txt
python run.py
```

The demo creates `artifacts/navigation_plan.csv`. All included data is synthetic. This is a research prototype, not a certified medical, safety, disaster-response, environmental, or public-health system. Validate with domain experts before deployment.

## License

MIT
