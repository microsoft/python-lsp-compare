# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261208T060318Z.json`

- Generated at: 20261208T060318Z
- Config: `github-releases`
- Servers: pyrefly, pylsp-mypy
- Baseline server: Pyrefly (pyrefly)
- Benchmarks: data_science, django, pandas, sqlalchemy, transformers, tsp_core, tsp_semantic, web

## Server Versions

| Server | Version | Source |
| --- | --- | --- |
| Pyrefly | 1.5.2 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyrefly/venv/bin/pyrefly |
| pylsp-mypy | 1.15.0 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pylsp-mypy/venv/bin/pylsp |

## Server Notes

- **Pyrefly**: Installed from PyPI into an isolated venv because GitHub release binaries are no longer published.
- **pylsp-mypy**: Uses python-lsp-server (pylsp) with the pylsp-mypy plugin.
- **pylsp-mypy**: LSP features like hover and completion are provided by pylsp/jedi, not mypy.
- **pylsp-mypy**: mypy contributes diagnostics only.


## Overview

| Server | Success | Benchmarks | Wall clock ms | Avg measured ms | Measured requests | Non-empty % | Failed points |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | no | 8 | 6135.45 | 7.34 | 205 | 97% | 2 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | no | 6 | 209991.01 | 268.15 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 582.72 | 6.07 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | no | 6725.91 | 91.63 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 3.46 | 7.49 | 100% | 250.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 144.36 | 297.88 | 100% | 188.00 | -62.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 1.59 | 2.14 | 100% | 7910.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 160.13 | 160.95 | 100% | 4134.00 | -3776.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 0.69 | 2.32 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 0.92 | 1.00 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | no | 3.80 | 4.14 | 0% | 0.00 | -168.00 | fail (10) |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 20.36 | 37.33 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 4.24 | 4.81 | 100% | 2546.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 148.96 | 150.09 | 100% | 5662.00 | +3116.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 250.00).
- dataframe describe hover: result differences detected (4134.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 174.32 | 1.75 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 6551.65 | 144.81 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 1.92 | 3.10 | 100% | 15.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 148.74 | 413.36 | 100% | 2.00 | -13.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 1.83 | 3.12 | 100% | 298.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 138.92 | 139.26 | 100% | 57.00 | -241.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 0.44 | 1.32 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 0.86 | 0.90 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 2.21 | 4.26 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 216.04 | 247.50 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 2.36 | 3.60 | 100% | 858.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 219.47 | 221.09 | 100% | 71.00 | -787.00 | pass |

### Result Differences

- queryset completion: result differences detected (15.00, 2.00).
- queryset filter hover: result differences detected (298.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (71.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 480.45 | 4.73 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 6651.75 | 113.81 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 3.58 | 7.89 | 100% | 16.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 50.31 | 69.07 | 100% | 6.00 | -10.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 2.22 | 2.39 | 100% | 2759.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 169.08 | 170.97 | 100% | 301.00 | -2458.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 0.28 | 0.29 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 1.26 | 1.41 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 13.82 | 18.60 | 100% | 274.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 189.33 | 195.25 | 100% | 441.00 | +167.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 3.75 | 8.59 | 100% | 943.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 159.07 | 159.86 | 100% | 232.00 | -711.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (16.00, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 441.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 510.57 | 2.33 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | no | 6050.55 | 93.26 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 2.67 | 7.61 | 100% | 15.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 132.02 | 270.91 | 100% | 1.00 | -14.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 2.19 | 3.34 | 100% | 15239.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 270.15 | 276.81 | 100% | 10498.00 | -4741.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 0.22 | 0.26 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 0.81 | 0.85 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 3.54 | 5.04 | 100% | 40.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | no | 32.16 | 34.14 | 0% | 0.00 | -40.00 | fail (10) |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 3.02 | 3.40 | 100% | 2249.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | no | 31.19 | 32.52 | 0% | 0.00 | -2249.00 | fail (10) |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 15239.00).
- edit query then complete (edit+completion): result differences detected (0.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 1352.81 | 3.90 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | no | 179930.11 | 1077.63 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 6.34 | 24.71 | 100% | 15.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 123.97 | 141.37 | 100% | 2.00 | -13.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 0.14 | 0.17 | 100% | 48.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | no | 2005.91 | 2075.17 | 0% | 0.00 | -48.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 0.18 | 0.19 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 1418.39 | 1495.03 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 2.61 | 2.88 | 0% | 0.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 6.15 | 14.46 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 6.70 | 8.50 | 100% | 33.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | no | 1837.28 | 1868.49 | 0% | 0.00 | -33.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (15.00, 2.00).
- pipeline hover: result differences detected (0.00, 48.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 33.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | no | 235.51 | 0.28 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 0.91 | 1.07 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 0.20 | 0.24 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 0.18 | 0.21 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 0.20 | 0.22 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 0.20 | 0.23 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 0.20 | 0.22 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 2399.39 | 59.84 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 20.52 | 53.12 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 111.03 | 132.13 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 47.97 | 53.77 | 100% | 75.00 | 0.00 | pass |

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 399.67 | 5.02 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 4081.03 | 87.75 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 8.39 | 14.66 | 100% | 276.60 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 67.91 | 112.98 | 100% | 1.00 | -275.60 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 1.70 | 2.89 | 100% | 217.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 90.01 | 147.27 | 100% | 359.00 | +142.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 3.50 | 4.02 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 4.06 | 5.84 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 4.54 | 7.08 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 75.27 | 80.81 | 100% | 57.00 | 0.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261208T060318Z.json) | yes | 6.44 | 14.01 | 100% | 2884.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261208T060318Z.json) | yes | 202.08 | 203.22 | 100% | 880.00 | -2004.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 276.60).
- client session hover: result differences detected (217.00, 359.00).
- edit response then hover (edit+hover): result differences detected (2884.00, 880.00).
