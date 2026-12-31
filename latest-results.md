# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261231T060305Z.json`

- Generated at: 20261231T060305Z
- Config: `github-releases`
- Servers: pyright, ty, pyrefly, pylsp-mypy
- Baseline server: Pyright (pyright)
- Benchmarks: data_science, django, pandas, sqlalchemy, transformers, web, tsp_core, tsp_semantic

## Server Versions

| Server | Version | Source |
| --- | --- | --- |
| Pyright | 1.1.414 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyright/1.1.414/package/dist/pyright-langserver.js |
| Ty | 1.5.0 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/ty/1.5.0/ty-x86_64-unknown-linux-gnu/ty |
| Pyrefly | 1.5.3 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyrefly/venv/bin/pyrefly |
| pylsp-mypy | 1.15.0 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pylsp-mypy/venv/bin/pylsp |

## Server Notes

- **Pyright**: Requires Node.js to be installed.
- **Pyrefly**: Installed from PyPI into an isolated venv because GitHub release binaries are no longer published.
- **pylsp-mypy**: Uses python-lsp-server (pylsp) with the pylsp-mypy plugin.
- **pylsp-mypy**: LSP features like hover and completion are provided by pylsp/jedi, not mypy.
- **pylsp-mypy**: mypy contributes diagnostics only.


## Overview

| Server | Success | Benchmarks | Wall clock ms | Avg measured ms | Measured requests | Non-empty % | Failed points |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 6 | 2133.59 | 2.90 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | no | 8 | 4288.86 | 3.49 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 6 | 36407.06 | 65.12 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | no | 6 | 193350.50 | 238.81 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 344.46 | 3.58 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 709.35 | 6.88 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | no | 5280.57 | 61.79 | 5 | 25 | 80% | 1 |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 4517.36 | 84.55 | 5 | 25 | 100% | 0 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 1.17 | 1.41 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 2.58 | 3.02 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 12.55 | 18.14 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 85.33 | 215.18 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 0.13 | 0.15 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 1.11 | 1.50 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 1.22 | 1.32 | 100% | 7911.00 | +3892.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 114.50 | 116.65 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 0.10 | 0.11 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 0.36 | 0.61 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 0.58 | 0.62 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | no | 2.54 | 2.69 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 13.58 | 15.95 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 27.46 | 62.21 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 371.15 | 433.39 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 2.96 | 3.04 | 100% | 273.00 | -10.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 3.04 | 5.31 | 100% | 1500.00 | +1217.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 37.57 | 40.49 | 100% | 283.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 106.00 | 112.97 | 100% | 5639.00 | +5356.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7911.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (1500.00, 273.00, 283.00, 5639.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 122.02 | 0.81 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 150.51 | 1.37 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 984.96 | 9.81 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 4732.04 | 104.17 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 1.60 | 3.54 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 3.33 | 5.45 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 3.71 | 5.81 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 105.10 | 284.53 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 0.10 | 0.11 | 100% | 46.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 0.33 | 0.83 | 100% | 298.00 | +241.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 0.35 | 0.40 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 101.56 | 105.08 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 0.10 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 0.25 | 0.29 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 0.65 | 0.75 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 1.66 | 4.12 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 2.36 | 3.08 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 18.39 | 19.67 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 162.84 | 215.89 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 0.36 | 0.38 | 100% | 858.00 | +775.00 | pass |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 0.97 | 1.00 | 100% | 100.00 | +17.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 26.35 | 31.46 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 150.71 | 154.04 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 465.09 | 3.94 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 525.78 | 5.27 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 5072.79 | 86.01 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 15629.77 | 193.57 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 2.95 | 5.51 | 100% | 16.00 | -258.20 | pass |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 11.41 | 14.21 | 100% | 1000.00 | +725.80 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 40.25 | 55.92 | 100% | 6.00 | -268.20 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 55.89 | 183.75 | 100% | 274.20 | 0.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 0.14 | 0.17 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 0.53 | 0.63 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 2.88 | 3.63 | 100% | 2764.00 | +2414.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 128.05 | 133.67 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 0.09 | 0.10 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 0.24 | 0.30 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 0.77 | 0.85 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 2.94 | 3.72 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 7.48 | 11.55 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 12.56 | 13.33 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 145.49 | 153.91 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 901.25 | 2989.35 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 2.16 | 2.24 | 100% | 4441.00 | +149.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 3.44 | 5.88 | 100% | 943.00 | -3349.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 9.93 | 15.03 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 115.49 | 118.32 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 274.20, 6.00).
- dataframe groupby hover: result differences detected (2764.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 225.89 | 1.60 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 357.17 | 1.70 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 2581.52 | 34.80 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | no | 4275.30 | 57.68 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 1.40 | 5.02 | 100% | 15.00 | +14.00 | pass |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 2.29 | 6.16 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 5.34 | 10.85 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 51.18 | 112.17 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 0.17 | 0.21 | 100% | 10621.00 | +42.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 0.82 | 0.95 | 100% | 10579.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 1.89 | 3.64 | 100% | 15239.00 | +4660.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 193.79 | 197.22 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 0.11 | 0.16 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 0.17 | 0.18 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 0.28 | 0.32 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 0.70 | 0.80 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 2.25 | 5.01 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 3.28 | 4.50 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | no | 21.11 | 21.55 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 99.82 | 151.21 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 2.16 | 2.20 | 100% | 951.00 | +58.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 2.81 | 2.85 | 100% | 2249.00 | +1356.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | no | 21.64 | 23.03 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 67.72 | 72.36 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 979.47 | 2.66 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 665.45 | 3.07 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 11612.86 | 61.39 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | no | 170863.39 | 1056.51 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 6.02 | 23.63 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 7.74 | 9.43 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 49.93 | 70.55 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 86.43 | 87.46 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 0.12 | 0.14 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 0.19 | 0.51 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 0.31 | 0.39 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | no | 2034.74 | 2138.64 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 0.11 | 0.13 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 0.13 | 0.16 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 0.29 | 0.39 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 1481.98 | 1640.41 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 2.04 | 2.31 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 4.30 | 5.72 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 5.23 | 9.57 | 0% | 0.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 5.29 | 11.36 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 1.71 | 3.74 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 3.06 | 3.15 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 251.18 | 342.52 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | no | 1677.38 | 1718.32 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 221.48 | 2.48 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 286.62 | 3.48 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 1080.60 | 6.60 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 3126.41 | 66.66 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 4.44 | 6.56 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 4.92 | 7.31 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 7.95 | 13.30 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 59.93 | 129.96 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 0.12 | 0.14 | 100% | 7.00 | -19.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 0.17 | 0.21 | 100% | 217.00 | +191.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 0.40 | 0.48 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 65.92 | 126.05 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 0.57 | 0.70 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 0.97 | 1.08 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 2.35 | 2.88 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 2.58 | 6.02 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 3.11 | 4.08 | 100% | 205.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 3.67 | 5.39 | 100% | 57.00 | -148.00 | pass |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 4.53 | 5.15 | 100% | 225.00 | +20.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 53.53 | 56.90 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261231T060305Z.json) | yes | 1.86 | 2.08 | 100% | 1555.00 | +1135.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 3.03 | 3.91 | 100% | 2884.00 | +2464.00 | pass |
| [Pyright](latest-results/pyright-20261231T060305Z.json) | yes | 24.50 | 28.05 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261231T060305Z.json) | yes | 151.54 | 155.35 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | no | 99.08 | 0.17 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 0.59 | 0.69 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 0.11 | 0.12 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 0.12 | 0.13 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 0.11 | 0.14 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 0.12 | 0.18 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 0.12 | 0.15 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 1270.05 | 14.78 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 6.72 | 11.19 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 34.37 | 36.31 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261231T060305Z.json) | yes | 3.24 | 3.28 | 100% | 75.00 | 0.00 | pass |
