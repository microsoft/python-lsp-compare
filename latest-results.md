# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261201T060423Z.json`

- Generated at: 20261201T060423Z
- Config: `github-releases`
- Servers: pyright, ty, pyrefly, pylsp-mypy
- Baseline server: Pyright (pyright)
- Benchmarks: data_science, django, pandas, sqlalchemy, transformers, web, tsp_core, tsp_semantic

## Server Versions

| Server | Version | Source |
| --- | --- | --- |
| Pyright | 1.1.414 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyright/1.1.414/package/dist/pyright-langserver.js |
| Ty | 0.0.115 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/ty/0.0.115/ty-x86_64-unknown-linux-gnu/ty |
| Pyrefly | 1.5.1 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyrefly/venv/bin/pyrefly |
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
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 6 | 2515.43 | 2.99 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | no | 8 | 4805.55 | 3.42 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 6 | 28179.90 | 42.38 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | no | 6 | 185819.79 | 270.75 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 288.32 | 2.76 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 579.65 | 4.94 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 3321.88 | 51.91 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | no | 5661.06 | 78.69 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 1.46 | 1.65 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 4.00 | 7.42 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 5.00 | 8.38 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 119.59 | 249.18 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 0.21 | 0.23 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 0.87 | 1.24 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 1.56 | 1.68 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 140.40 | 144.31 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 0.11 | 0.13 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 0.15 | 0.17 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 0.31 | 0.38 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 0.73 | 0.77 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | no | 3.17 | 3.36 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 8.97 | 10.68 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 15.88 | 36.83 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 230.82 | 343.11 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 3.05 | 3.13 | 100% | 267.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 3.09 | 4.06 | 100% | 2546.00 | +2268.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 22.54 | 25.02 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 129.54 | 132.04 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 172.48 | 1.56 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 169.72 | 1.83 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 1114.57 | 10.71 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 5543.60 | 123.34 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 3.05 | 3.66 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 3.54 | 6.07 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 4.23 | 6.25 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 133.75 | 268.50 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 0.14 | 0.16 | 100% | 46.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 0.22 | 0.24 | 100% | 298.00 | +241.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 0.39 | 0.45 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 121.40 | 123.79 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 0.11 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 0.13 | 0.15 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 0.26 | 0.32 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 0.78 | 0.81 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 2.71 | 3.23 | 100% | 104.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 3.17 | 5.31 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 19.05 | 22.22 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 177.43 | 207.94 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 1.32 | 1.35 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 2.60 | 3.27 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 29.62 | 34.30 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 183.32 | 189.20 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 436.40 | 3.10 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 579.18 | 6.20 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 6401.96 | 55.32 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 5812.94 | 107.81 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 2.99 | 5.51 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 14.16 | 17.73 | 100% | 1000.00 | +728.80 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 59.49 | 198.98 | 100% | 271.20 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 83.62 | 213.23 | 100% | 6.00 | -265.20 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 0.17 | 0.20 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 0.48 | 0.54 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 1.85 | 2.19 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 146.73 | 149.49 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 0.12 | 0.13 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 0.17 | 0.18 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 0.30 | 0.36 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 0.78 | 0.81 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 8.58 | 8.93 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 13.87 | 14.93 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 168.80 | 176.02 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 208.59 | 239.11 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 1.93 | 6.35 | 100% | 943.00 | -3349.00 | pass |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 2.69 | 2.70 | 100% | 4441.00 | +149.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 7.74 | 9.93 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 139.14 | 143.19 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 386.39 | 1.12 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 269.43 | 1.95 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 3007.82 | 40.04 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | no | 5082.17 | 68.08 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 2.68 | 6.88 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 2.70 | 6.88 | 100% | 15.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 15.77 | 19.85 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 50.47 | 100.07 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 0.26 | 0.27 | 100% | 10621.00 | +42.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 0.95 | 1.01 | 100% | 15239.00 | +4660.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 1.50 | 1.76 | 100% | 10579.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 237.37 | 241.34 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 0.12 | 0.14 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 0.26 | 0.28 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 0.33 | 0.36 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 0.79 | 0.84 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 1.20 | 1.21 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 3.64 | 4.19 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | no | 25.57 | 25.91 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 104.64 | 131.42 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 0.51 | 0.54 | 100% | 2249.00 | +1356.00 | pass |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 3.08 | 3.09 | 100% | 951.00 | +58.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | no | 26.21 | 26.84 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 77.97 | 88.25 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 1222.52 | 2.22 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 948.86 | 2.95 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 13143.07 | 89.18 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | no | 160289.69 | 1184.96 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 0.19 | 0.22 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 8.31 | 10.68 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 46.41 | 71.27 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 108.81 | 118.75 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 0.13 | 0.15 | 100% | 48.00 | +14.00 | pass |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 0.16 | 0.19 | 100% | 7.00 | -27.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 0.37 | 0.43 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | no | 2202.51 | 2238.44 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 0.14 | 0.16 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 0.17 | 0.19 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 0.32 | 0.35 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 1633.83 | 1720.55 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 1.82 | 5.26 | 0% | 0.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 1.97 | 2.08 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 3.16 | 3.38 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 5.49 | 6.31 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 2.97 | 2.99 | 100% | 7.00 | -23.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 8.80 | 17.83 | 100% | 33.00 | +3.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 393.33 | 416.24 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | no | 1977.68 | 2055.04 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 298.72 | 2.33 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 257.16 | 2.54 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 1190.61 | 7.12 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 3430.33 | 61.64 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 4.85 | 8.44 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 5.14 | 8.32 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 6.51 | 9.96 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 43.15 | 72.92 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 0.12 | 0.14 | 100% | 7.00 | -19.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 0.22 | 0.22 | 100% | 217.00 | +191.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 0.40 | 0.46 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 7.41 | 8.04 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 0.93 | 2.03 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 1.01 | 1.08 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 2.93 | 2.95 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 3.84 | 6.99 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 1.02 | 1.07 | 100% | 57.00 | -148.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 3.56 | 4.31 | 100% | 205.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 4.04 | 4.63 | 100% | 225.00 | +20.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 62.87 | 71.10 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 0.98 | 1.02 | 100% | 2884.00 | +2464.00 | pass |
| [Ty](latest-results/ty-20261201T060423Z.json) | yes | 2.38 | 2.41 | 100% | 1555.00 | +1135.00 | pass |
| [Pyright](latest-results/pyright-20261201T060423Z.json) | yes | 25.86 | 29.79 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261201T060423Z.json) | yes | 190.95 | 227.15 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | no | 121.24 | 0.21 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 0.70 | 0.77 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 0.13 | 0.15 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 0.17 | 0.18 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 0.14 | 0.15 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 0.15 | 0.16 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 0.15 | 0.17 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 1590.93 | 20.28 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 7.75 | 8.33 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 45.76 | 48.02 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261201T060423Z.json) | yes | 7.35 | 12.54 | 100% | 75.00 | 0.00 | pass |
