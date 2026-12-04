# Chart decisions
| Question | Preferred encoding |
|---|---|
| How much? | horizontal/vertical bars, zero baseline |
| How has it changed? | line, true time spacing for irregular samples |
| How are variables related? | scatter, not causal inference |
| What comprises a total? | stacked bar with denominator or table |
| What is exact? | table |

The built-in line chart uses equally spaced categorical labels, not a continuous time or numeric axis; use custom SVG for irregular intervals/scatter. Bars include zero; lines may use a narrower documented y-range. Avoid 3D, dual axes and unlabeled normalization. Show units, time windows, population, sample size, source, and uncertainty where applicable. Label missing data rather than silently replacing with zero; built-in chart requires complete series. Provide an accessible table of original values. Legend order must match series order. For bars, ordered groups plus labels/table offer redundancy; use patterns/direct labels for more demanding accessibility. Limit to 12 categories and 3 series in the renderer; use tables for long labels, larger datasets or exact precision. Never present synthetic demonstration data as real. Avoid overinterpreting small changes or charting incompatible units together.
