# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261228T060426Z.json`

- Generated at: 20261228T060426Z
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
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 6 | 2746.94 | 3.59 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | no | 8 | 5791.66 | 6.86 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 6 | 33958.76 | 60.52 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | no | 6 | 209455.71 | 266.36 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 349.26 | 3.18 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 507.07 | 3.77 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 4013.71 | 64.55 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | no | 6627.68 | 91.38 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 1.90 | 2.10 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 3.58 | 4.51 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 5.86 | 8.55 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 143.09 | 295.26 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 0.21 | 0.26 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 1.44 | 1.71 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 2.24 | 2.58 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 159.49 | 161.12 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 0.14 | 0.16 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 0.14 | 0.15 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 0.47 | 0.56 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 0.84 | 0.89 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | no | 3.93 | 4.30 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 10.01 | 11.66 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 11.97 | 14.32 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 285.15 | 422.43 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 0.91 | 2.46 | 100% | 2546.00 | +2268.00 | pass |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 3.65 | 3.69 | 100% | 267.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 29.82 | 36.04 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 149.55 | 150.68 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 207.18 | 1.94 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 187.17 | 1.99 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 1338.21 | 13.48 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 6492.08 | 142.12 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 3.66 | 6.34 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 4.40 | 7.28 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 4.81 | 7.36 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 143.91 | 389.02 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 0.15 | 0.17 | 100% | 46.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 0.26 | 0.50 | 100% | 298.00 | +241.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 0.60 | 0.67 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 139.40 | 141.28 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 0.13 | 0.14 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 0.14 | 0.16 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 0.42 | 0.49 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 0.91 | 0.98 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 2.86 | 5.49 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 3.31 | 3.60 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 25.20 | 27.55 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 209.75 | 245.33 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 1.73 | 1.83 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 3.04 | 3.73 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 36.37 | 43.22 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 216.64 | 220.02 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 479.42 | 5.28 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 671.92 | 6.91 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 6390.80 | 114.33 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 9309.30 | 129.66 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 1.52 | 4.96 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 16.40 | 20.37 | 100% | 1000.00 | +728.80 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 50.92 | 68.07 | 100% | 6.00 | -265.20 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 72.39 | 239.89 | 100% | 271.20 | 0.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 0.18 | 0.22 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 0.77 | 0.85 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 2.03 | 2.31 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 169.21 | 170.86 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 0.13 | 0.15 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 0.14 | 0.15 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 0.47 | 0.66 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 0.91 | 0.97 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 14.32 | 24.56 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 14.43 | 15.65 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 191.29 | 193.99 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 563.56 | 1126.16 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 3.41 | 3.46 | 100% | 4441.00 | +149.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 8.38 | 9.21 | 100% | 943.00 | -3349.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 11.11 | 13.37 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 159.35 | 160.15 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 428.03 | 1.89 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 325.92 | 2.38 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 3501.38 | 48.51 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | no | 6104.00 | 90.35 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 2.20 | 6.68 | 100% | 15.00 | +14.00 | pass |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 3.14 | 8.13 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 17.35 | 24.27 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 120.26 | 262.46 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 0.24 | 0.28 | 100% | 10621.00 | +42.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 1.12 | 1.15 | 100% | 15239.00 | +4660.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 1.52 | 1.76 | 100% | 10579.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 266.49 | 271.86 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 0.13 | 0.14 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 0.25 | 0.26 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 0.42 | 0.50 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 0.91 | 0.95 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 1.80 | 4.44 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 4.61 | 5.43 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | no | 31.93 | 32.68 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 131.08 | 166.14 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 3.79 | 3.82 | 100% | 951.00 | +58.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 4.06 | 5.74 | 100% | 2249.00 | +1356.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | no | 32.18 | 32.96 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 92.20 | 102.97 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 1323.21 | 3.03 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 904.37 | 4.10 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 14376.86 | 97.92 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | no | 179893.92 | 1076.33 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 6.24 | 24.07 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 9.76 | 12.38 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 45.73 | 73.31 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 117.39 | 118.40 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 0.18 | 0.21 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 0.23 | 0.45 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 0.41 | 0.54 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | no | 2038.95 | 2100.91 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 0.18 | 0.20 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 0.18 | 0.19 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 0.43 | 0.48 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 1425.50 | 1479.03 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 2.41 | 2.55 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 5.43 | 6.10 | 100% | 23.00 | +23.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 6.28 | 20.46 | 0% | 0.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 7.87 | 11.63 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 2.23 | 7.55 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 4.93 | 4.97 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 435.19 | 458.44 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | no | 1797.43 | 1857.59 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 288.29 | 3.00 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 412.23 | 5.29 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 1419.30 | 9.00 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 3947.23 | 83.63 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 5.88 | 10.02 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 5.99 | 9.36 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 11.80 | 14.13 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 64.66 | 108.32 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 0.15 | 0.16 | 100% | 7.00 | -19.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 0.58 | 0.67 | 100% | 26.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 2.30 | 2.92 | 100% | 217.00 | +191.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 76.28 | 119.95 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 0.87 | 0.94 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 1.36 | 1.44 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 3.35 | 3.99 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 4.70 | 5.92 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 4.53 | 5.73 | 100% | 205.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 4.74 | 5.46 | 100% | 225.00 | +20.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 6.50 | 15.76 | 100% | 57.00 | -148.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 72.84 | 75.16 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 1.16 | 2.68 | 100% | 2884.00 | +2464.00 | pass |
| [Ty](latest-results/ty-20261228T060426Z.json) | yes | 2.75 | 2.77 | 100% | 1555.00 | +1135.00 | pass |
| [Pyright](latest-results/pyright-20261228T060426Z.json) | yes | 33.14 | 35.94 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261228T060426Z.json) | yes | 201.03 | 204.11 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | no | 139.38 | 0.33 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 1.28 | 2.63 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 0.16 | 0.17 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 0.21 | 0.23 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 0.22 | 0.24 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 0.19 | 0.27 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 0.22 | 0.25 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 2315.16 | 57.44 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 13.76 | 29.77 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 98.16 | 142.99 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261228T060426Z.json) | yes | 60.41 | 77.95 | 100% | 75.00 | 0.00 | pass |
