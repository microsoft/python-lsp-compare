# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261130T060513Z.json`

- Generated at: 20261130T060513Z
- Config: `github-releases`
- Servers: pyright, ty, pyrefly, pylsp-mypy
- Baseline server: Pyright (pyright)
- Benchmarks: data_science, django, pandas, sqlalchemy, transformers, web, tsp_core, tsp_semantic

## Server Versions

| Server | Version | Source |
| --- | --- | --- |
| Pyright | 1.1.414 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyright/1.1.414/package/dist/pyright-langserver.js |
| Ty | 0.0.114 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/ty/0.0.114/ty-x86_64-unknown-linux-gnu/ty |
| Pyrefly | 1.5.0 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyrefly/venv/bin/pyrefly |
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
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 6 | 2616.42 | 3.11 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | no | 8 | 4966.13 | 4.31 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 6 | 29122.87 | 47.63 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | no | 6 | 188888.86 | 274.40 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 300.59 | 2.94 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 756.35 | 3.29 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 3361.58 | 52.29 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | no | 5845.23 | 79.85 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 1.47 | 1.67 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 1.48 | 3.09 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 4.72 | 8.55 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 126.81 | 225.57 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 0.21 | 0.23 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 1.06 | 1.36 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 2.35 | 5.44 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 141.90 | 147.19 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 0.12 | 0.13 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 0.12 | 0.13 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 0.32 | 0.37 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 0.75 | 0.81 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | no | 2.99 | 3.10 | 0% | 0.00 | -168.00 | fail (10) |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 9.11 | 10.41 | 100% | 168.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 9.83 | 11.19 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 231.49 | 347.17 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 3.08 | 3.20 | 100% | 267.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 3.39 | 3.67 | 100% | 2546.00 | +2268.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 23.84 | 25.00 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 126.83 | 128.27 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 151.35 | 1.33 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 176.87 | 1.60 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 1105.82 | 10.86 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 5604.98 | 125.19 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 0.83 | 2.66 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 3.73 | 6.31 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 3.73 | 6.03 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 133.22 | 375.13 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 0.12 | 0.14 | 100% | 46.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 0.41 | 0.45 | 100% | 57.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 0.96 | 2.23 | 100% | 298.00 | +241.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 123.03 | 125.23 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 0.10 | 0.11 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 0.29 | 0.33 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 0.73 | 0.78 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 1.54 | 2.76 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 1.97 | 3.45 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 2.69 | 3.18 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 19.95 | 21.36 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 185.69 | 222.12 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 1.33 | 1.36 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 1.36 | 2.80 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 29.92 | 35.00 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 183.29 | 186.71 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 404.84 | 3.15 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 587.41 | 6.31 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 7101.19 | 83.83 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 5844.28 | 108.19 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 1.76 | 5.04 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 14.57 | 17.60 | 100% | 1000.00 | +728.80 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 61.23 | 205.05 | 100% | 271.20 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 88.50 | 235.44 | 100% | 6.00 | -265.20 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 0.16 | 0.18 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 0.49 | 0.56 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 1.68 | 2.24 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 146.14 | 150.68 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 0.11 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 0.15 | 0.17 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 0.29 | 0.35 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 0.79 | 0.81 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 7.85 | 8.01 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 14.01 | 14.41 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 168.57 | 176.33 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 348.10 | 785.20 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 2.72 | 2.76 | 100% | 4441.00 | +149.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 4.31 | 7.45 | 100% | 943.00 | -3349.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 9.04 | 11.38 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 136.94 | 137.87 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 374.35 | 1.62 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 283.37 | 2.03 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 3007.88 | 40.49 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | no | 5151.25 | 70.56 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 2.87 | 7.51 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 3.49 | 6.58 | 100% | 15.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 15.41 | 17.81 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 57.44 | 132.15 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 0.25 | 0.26 | 100% | 10621.00 | +42.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 0.95 | 0.99 | 100% | 15239.00 | +4660.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 1.72 | 2.54 | 100% | 10579.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 241.60 | 258.91 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 0.11 | 0.13 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 0.22 | 0.24 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 0.35 | 0.39 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 0.83 | 1.05 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 2.36 | 6.21 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 3.81 | 4.57 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | no | 25.38 | 25.79 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 109.22 | 132.96 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 1.05 | 2.98 | 100% | 2249.00 | +1356.00 | pass |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 3.11 | 3.15 | 100% | 951.00 | +58.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | no | 27.54 | 27.65 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 75.74 | 85.92 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 1104.00 | 2.21 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 1003.91 | 3.23 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 13368.84 | 91.29 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | no | 162654.01 | 1196.82 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 5.45 | 21.28 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 9.62 | 11.81 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 48.16 | 74.19 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 106.63 | 119.39 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 0.15 | 0.19 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 0.19 | 0.42 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 0.39 | 0.44 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | no | 2235.24 | 2285.89 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 0.13 | 0.14 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 0.14 | 0.16 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 0.32 | 0.35 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 1635.09 | 1678.73 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 1.92 | 2.00 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 3.23 | 3.43 | 100% | 23.00 | +23.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 4.86 | 8.61 | 0% | 0.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 5.33 | 6.04 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 0.43 | 0.46 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 2.99 | 3.02 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 402.25 | 421.98 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | no | 2005.19 | 2050.34 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 264.29 | 2.54 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 334.69 | 4.45 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 1177.56 | 7.02 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 3789.11 | 65.83 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 4.44 | 7.15 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 5.40 | 8.47 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 9.05 | 12.08 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 51.40 | 90.35 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 0.12 | 0.14 | 100% | 7.00 | -19.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 0.39 | 0.44 | 100% | 26.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 2.09 | 2.98 | 100% | 217.00 | +191.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 13.68 | 21.11 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 0.60 | 0.72 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 0.96 | 1.09 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 3.71 | 5.50 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 12.05 | 36.35 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 2.58 | 3.28 | 100% | 57.00 | -148.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 3.67 | 5.23 | 100% | 205.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 3.88 | 4.25 | 100% | 225.00 | +20.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 65.53 | 69.33 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261130T060513Z.json) | yes | 2.34 | 2.35 | 100% | 1555.00 | +1135.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 4.81 | 11.80 | 100% | 2884.00 | +2464.00 | pass |
| [Pyright](latest-results/pyright-20261130T060513Z.json) | yes | 26.00 | 27.99 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261130T060513Z.json) | yes | 186.46 | 203.52 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | no | 113.53 | 0.29 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 1.32 | 3.35 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 0.13 | 0.14 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 0.19 | 0.20 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 0.13 | 0.14 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 0.15 | 0.20 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 0.13 | 0.14 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 1727.01 | 31.33 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 7.84 | 8.14 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 79.21 | 126.63 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261130T060513Z.json) | yes | 6.94 | 12.83 | 100% | 75.00 | 0.00 | pass |
