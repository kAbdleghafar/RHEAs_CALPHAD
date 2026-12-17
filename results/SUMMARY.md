# CALPHAD screening of the 1000 ML_RHEAs compositions

Database: RHEA6-SGTE (open, SGTE binary collection). Feasible = single BCC field at least 100 K wide directly below the solidus.

| set | alloys | feasible | Laves below solidus | other 2nd phase | single BCC 1073 K | single BCC 1273 K | single BCC 1473 K |
|---|---:|---:|---:|---:|---:|---:|---:|
| all screened | 1000 | 992 | 2 | 6 | 377 | 578 | 785 |
| 2-objective front (E, G/B) | 41 | 41 | 0 | 0 | 40 | 40 | 41 |
| 3-objective front (E, G/B, sigma_y) | 172 | 168 | 2 | 2 | 84 | 102 | 120 |
| shortlist (3-obj, sigma_y>1200, G/B<0.35) | 71 | 69 | 0 | 2 | 6 | 13 | 28 |

After removing CALPHAD-infeasible alloys and recomputing the fronts: 2-objective front 41, 3-objective front 171, shortlist 72.

## Original shortlist, highest sigma_y first

| Alloy                                       |   sigma_y_MPa |   E_GPa |   Pugh |   T_solidus_K |   freezing_range_K |   T_solvus_K |   bcc_window_K | first_second_phase   | phases_1273K       | phases_1073K            | calphad_feasible   |
|:--------------------------------------------|--------------:|--------:|-------:|--------------:|-------------------:|-------------:|---------------:|:---------------------|:-------------------|:------------------------|:-------------------|
| Zr15.625Nb28.125Mo56.25                     |          2853 |     197 |  0.344 |          2067 |                584 |         1505 |            562 | BCC_A2#2             | BCC_A2#2+C15_LAVES | BCC_A2#2+C15_LAVES      | True               |
| Nb15.625Mo62.5Hf21.875                      |          2807 |     200 |  0.347 |          2398 |                275 |         1620 |            778 | C15_LAVES            | BCC_A2+C15_LAVES   | BCC_A2+C15_LAVES        | True               |
| Ti12.5Zr15.625Mo59.375Ta12.5                |          2740 |     186 |  0.333 |          2042 |                581 |         1558 |            484 | C15_LAVES            | BCC_A2+C15_LAVES   | BCC_A2+C15_LAVES        | True               |
| Zr25Mo46.875Ta28.125                        |          2740 |     163 |  0.306 |          1917 |                744 |         1880 |             38 | BCC_A2#2             | BCC_A2#2+C15_LAVES | BCC_A2#2+C15_LAVES      | False              |
| Zr21.875Mo46.875Ta31.25                     |          2737 |     172 |  0.316 |          1948 |                762 |         1836 |            112 | BCC_A2#2             | BCC_A2#2+C15_LAVES | BCC_A2#2+C15_LAVES      | True               |
| Zr21.875Nb25Mo50Hf3.125                     |          2731 |     164 |  0.312 |          1980 |                569 |         1627 |            353 | BCC_A2#2             | BCC_A2#2+C15_LAVES | BCC_A2+C15_LAVES+HCP_A3 | True               |
| Nb9.375Mo56.25Ta12.5Hf21.875                |          2722 |     201 |  0.349 |          2411 |                312 |         1417 |            994 | C15_LAVES            | BCC_A2+C15_LAVES   | BCC_A2+C15_LAVES        | True               |
| Ti9.375Nb3.125Mo65.625Hf21.875              |          2681 |     188 |  0.334 |          2355 |                275 |         1605 |            750 | C15_LAVES            | BCC_A2+C15_LAVES   | BCC_A2+C15_LAVES        | True               |
| Ti15.625Zr15.625Mo56.25Ta12.5               |          2595 |     178 |  0.326 |          2042 |                553 |         1463 |            579 | C15_LAVES            | BCC_A2+C15_LAVES   | BCC_A2+C15_LAVES        | True               |
| Ti6.25Zr12.5Mo50Ta28.125Hf3.125             |          2580 |     189 |  0.332 |          2167 |                572 |         1423 |            744 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2+C15_LAVES      | True               |
| Zr25Nb18.75Mo43.75Ta12.5                    |          2542 |     155 |  0.302 |          1952 |                638 |         1764 |            188 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2+C15_LAVES      | True               |
| Zr18.75Mo40.625Ta40.625                     |          2492 |     175 |  0.318 |          2042 |                734 |         1805 |            238 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Zr28.125Nb12.5Mo40.625Ta18.75               |          2419 |     145 |  0.29  |          1939 |                638 |         1839 |            100 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2+C15_LAVES      | True               |
| Zr25Nb3.125Mo37.5Ta34.375                   |          2371 |     152 |  0.297 |          1973 |                700 |         1889 |             84 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | False              |
| Zr18.75Nb31.25Mo40.625Ta9.375               |          2349 |     164 |  0.308 |          2070 |                572 |         1633 |            438 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Zr9.375Nb6.25Mo43.75Ta34.375Hf6.25          |          2342 |     184 |  0.322 |          2336 |                484 |         1389 |            947 | BCC_A2#2             | BCC_A2#2           | BCC_A2+C15_LAVES+HCP_A3 | True               |
| Ti25Zr21.875Mo53.125                        |          2320 |     138 |  0.288 |          1955 |                400 |         1555 |            400 | C15_LAVES            | BCC_A2+C15_LAVES   | BCC_A2+C15_LAVES        | True               |
| Zr28.125Nb25Mo37.5Ta9.375                   |          2258 |     139 |  0.284 |          1955 |                581 |         1789 |            166 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Zr12.5Nb9.375Mo40.625Ta37.5                 |          2242 |     184 |  0.32  |          2277 |                562 |         1561 |            716 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Ti9.375Zr25Mo37.5Ta28.125                   |          2211 |     140 |  0.284 |          1967 |                603 |         1727 |            241 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Ti9.375Zr12.5Nb25Mo43.75Ta9.375             |          2163 |     173 |  0.316 |          2180 |                466 |         1367 |            812 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Ti28.125Zr21.875Mo50                        |          2161 |     130 |  0.28  |          1952 |                369 |         1475 |            477 | C15_LAVES            | BCC_A2+C15_LAVES   | BCC_A2+C15_LAVES        | True               |
| Ti12.5Zr12.5Nb6.25Mo43.75Ta9.375Hf15.625    |          2133 |     136 |  0.282 |          2114 |                369 |         1257 |            857 | C15_LAVES            | BCC_A2             | BCC_A2#2+C15_LAVES      | True               |
| Zr9.375Mo34.375Ta37.5Hf18.75                |          2091 |     151 |  0.294 |          2267 |                475 |         1377 |            891 | BCC_A2#2             | BCC_A2+HCP_A3      | BCC_A2+C15_LAVES+HCP_A3 | True               |
| Zr28.125Nb37.5Mo34.375                      |          2081 |     131 |  0.275 |          1964 |                534 |         1767 |            197 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Ti9.375Zr21.875Nb18.75Mo37.5Ta6.25Hf6.25    |          2056 |     129 |  0.274 |          2020 |                438 |         1498 |            522 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Zr12.5Mo34.375Ta53.125                      |          2045 |     175 |  0.308 |          2283 |                619 |         1648 |            634 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Nb28.125Mo40.625Hf31.25                     |          2037 |     146 |  0.292 |          2289 |                238 |         1285 |           1004 | HCP_A3               | BCC_A2+HCP_A3      | BCC_A2+C15_LAVES+HCP_A3 | True               |
| Ti3.125Zr31.25Nb31.25Mo34.375               |          2002 |     121 |  0.263 |          1939 |                497 |         1752 |            188 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Ti15.625Zr25Mo34.375Ta25                    |          1993 |     128 |  0.273 |          1970 |                528 |         1617 |            353 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Zr9.375Nb28.125Mo37.5Hf25                   |          1966 |     131 |  0.274 |          2189 |                281 |         1314 |            875 | HCP_A3               | BCC_A2+HCP_A3      | BCC_A2+C15_LAVES+HCP_A3 | True               |
| Zr28.125Nb34.375Mo31.25Ta6.25               |          1935 |     125 |  0.266 |          1989 |                531 |         1767 |            222 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Ti12.5Zr18.75Mo31.25Ta37.5                  |          1908 |     141 |  0.28  |          2055 |                591 |         1620 |            434 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Ti9.375Zr31.25Nb12.5Mo31.25Ta15.625         |          1889 |     116 |  0.256 |          1955 |                481 |         1702 |            253 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Zr15.625Nb12.5Mo28.125Ta43.75               |          1882 |     157 |  0.294 |          2233 |                578 |         1661 |            572 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Zr21.875Nb40.625Mo31.25Hf6.25               |          1860 |     126 |  0.268 |          2073 |                431 |         1639 |            434 | BCC_A2#2             | BCC_A2#2           | BCC_A2+HCP_A3           | True               |
| Ti9.375Nb31.25Mo50Hf9.375                   |          1826 |     191 |  0.336 |          2502 |                181 |          933 |           1569 | C15_LAVES            | BCC_A2             | BCC_A2                  | True               |
| Ti3.125Zr18.75Nb9.375Mo28.125Ta28.125Hf12.5 |          1819 |     127 |  0.27  |          2133 |                450 |         1592 |            541 | BCC_A2#2             | BCC_A2#2           | BCC_A2+HCP_A3           | True               |
| Ti25Mo65.625Hf9.375                         |          1808 |     191 |  0.34  |          2423 |                197 |          855 |           1569 | C15_LAVES            | BCC_A2             | BCC_A2                  | True               |
| Ti18.75Zr9.375Mo40.625Ta31.25               |          1791 |     164 |  0.303 |          2230 |                472 |         1251 |            978 | BCC_A2#2             | BCC_A2             | BCC_A2#2                | True               |
| Zr31.25Nb28.125Mo25Ta15.625                 |          1784 |     120 |  0.262 |          2014 |                503 |         1805 |            209 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Ti9.375Zr25Mo25Ta40.625                     |          1782 |     127 |  0.268 |          2023 |                572 |         1780 |            244 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Zr21.875Nb31.25Mo25Ta21.875                 |          1772 |     134 |  0.272 |          2120 |                522 |         1683 |            438 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Zr37.5Nb34.375Mo28.125                      |          1769 |     109 |  0.248 |          1948 |                444 |         1773 |            175 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Zr6.25Mo37.5Ta56.25                         |          1763 |     189 |  0.31  |          2611 |                394 |         1333 |           1278 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Nb46.875Mo37.5Hf15.625                      |          1756 |     165 |  0.306 |          2477 |                188 |         1127 |           1350 | HCP_A3               | BCC_A2             | BCC_A2+HCP_A3           | True               |
| Zr12.5Mo25Ta62.5                            |          1742 |     165 |  0.298 |          2317 |                616 |         1670 |            647 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Zr6.25Nb40.625Mo37.5Ta15.625                |          1741 |     190 |  0.33  |          2586 |                222 |         1198 |           1388 | BCC_A2#2             | BCC_A2             | BCC_A2#2                | True               |
| Zr31.25Nb18.75Mo21.875Ta28.125              |          1722 |     120 |  0.262 |          2042 |                512 |         1848 |            194 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Nb15.625Mo34.375Ta37.5Hf12.5                |          1686 |     176 |  0.306 |          2652 |                241 |          998 |           1653 | HCP_A3               | BCC_A2             | BCC_A2                  | True               |
| Zr31.25Nb43.75Mo25                          |          1676 |     112 |  0.252 |          1998 |                466 |         1770 |            228 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Zr6.25Nb3.125Mo34.375Ta56.25                |          1665 |     183 |  0.304 |          2620 |                381 |         1320 |           1300 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Ti28.125Mo46.875Ta9.375Hf15.625             |          1649 |     145 |  0.29  |          2289 |                247 |         1033 |           1256 | C15_LAVES            | BCC_A2             | BCC_A2                  | True               |
| Ti9.375Zr12.5Nb15.625Mo25Ta25Hf12.5         |          1619 |     128 |  0.27  |          2186 |                400 |         1398 |            788 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2+HCP_A3         | True               |
| Ti28.125Nb9.375Mo46.875Hf15.625             |          1612 |     142 |  0.288 |          2267 |                219 |         1014 |           1253 | C15_LAVES            | BCC_A2             | BCC_A2                  | True               |
| Ti9.375Nb37.5Mo46.875Hf6.25                 |          1604 |     195 |  0.34  |          2561 |                141 |          817 |           1744 | C15_LAVES            | BCC_A2             | BCC_A2                  | True               |
| Zr3.125Mo25Ta59.375Hf12.5                   |          1601 |     165 |  0.302 |          2577 |                400 |         1242 |           1334 | HCP_A3               | BCC_A2             | BCC_A2+HCP_A3           | True               |
| Zr25Nb53.125Mo21.875                        |          1561 |     117 |  0.253 |          2077 |                450 |         1667 |            409 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Zr12.5Nb50Mo25Ta12.5                        |          1560 |     148 |  0.286 |          2364 |                341 |         1414 |            950 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Zr21.875Nb56.25Mo21.875                     |          1558 |     123 |  0.26  |          2123 |                434 |         1614 |            509 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Zr21.875Nb43.75Mo18.75Ta15.625              |          1538 |     127 |  0.266 |          2164 |                447 |         1614 |            550 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Ti9.375Zr25Nb37.5Mo25Hf3.125                |          1531 |     106 |  0.244 |          2020 |                400 |         1586 |            434 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Zr6.25Mo28.125Ta65.625                      |          1515 |     178 |  0.298 |          2620 |                422 |         1348 |           1272 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Zr6.25Nb46.875Mo25Hf21.875                  |          1515 |     125 |  0.265 |          2289 |                231 |         1392 |            897 | HCP_A3               | BCC_A2+HCP_A3      | BCC_A2+HCP_A3           | True               |
| Nb50Mo25Hf25                                |          1471 |     135 |  0.279 |          2370 |                188 |         1392 |            978 | HCP_A3               | BCC_A2+HCP_A3      | BCC_A2+HCP_A3           | True               |
| Zr12.5Mo15.625Ta71.875                      |          1417 |     154 |  0.287 |          2333 |                631 |         1689 |            644 | BCC_A2#2             | BCC_A2#2           | BCC_A2+HCP_A3           | True               |
| Zr9.375Mo18.75Ta71.875                      |          1414 |     164 |  0.292 |          2452 |                562 |         1545 |            906 | BCC_A2#2             | BCC_A2#2           | BCC_A2+HCP_A3           | True               |
| Zr18.75Nb56.25Mo15.625Ta9.375               |          1389 |     127 |  0.266 |          2242 |                375 |         1498 |            744 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                | True               |
| Zr12.5Mo12.5Ta75                            |          1339 |     154 |  0.29  |          2333 |                641 |         1695 |            638 | BCC_A2#2             | BCC_A2#2           | BCC_A2+HCP_A3           | True               |
| Nb12.5Mo18.75Ta53.125Hf15.625               |          1269 |     152 |  0.286 |          2673 |                281 |         1214 |           1459 | HCP_A3               | BCC_A2             | BCC_A2+HCP_A3           | True               |
| Ti3.125Nb53.125Mo21.875Ta6.25Hf15.625       |          1205 |     136 |  0.272 |          2470 |                175 |         1251 |           1219 | HCP_A3               | BCC_A2             | BCC_A2+HCP_A3           | True               |

## CALPHAD-feasible shortlist, highest sigma_y first

| Alloy                                       |   sigma_y_MPa |   E_GPa |   Pugh |   T_solidus_K |   freezing_range_K |   T_solvus_K |   bcc_window_K | first_second_phase   | phases_1273K       | phases_1073K            |
|:--------------------------------------------|--------------:|--------:|-------:|--------------:|-------------------:|-------------:|---------------:|:---------------------|:-------------------|:------------------------|
| Zr15.625Nb28.125Mo56.25                     |          2853 |     197 |  0.344 |          2067 |                584 |         1505 |            562 | BCC_A2#2             | BCC_A2#2+C15_LAVES | BCC_A2#2+C15_LAVES      |
| Nb15.625Mo62.5Hf21.875                      |          2807 |     200 |  0.347 |          2398 |                275 |         1620 |            778 | C15_LAVES            | BCC_A2+C15_LAVES   | BCC_A2+C15_LAVES        |
| Ti12.5Zr15.625Mo59.375Ta12.5                |          2740 |     186 |  0.333 |          2042 |                581 |         1558 |            484 | C15_LAVES            | BCC_A2+C15_LAVES   | BCC_A2+C15_LAVES        |
| Zr21.875Mo46.875Ta31.25                     |          2737 |     172 |  0.316 |          1948 |                762 |         1836 |            112 | BCC_A2#2             | BCC_A2#2+C15_LAVES | BCC_A2#2+C15_LAVES      |
| Zr21.875Nb25Mo50Hf3.125                     |          2731 |     164 |  0.312 |          1980 |                569 |         1627 |            353 | BCC_A2#2             | BCC_A2#2+C15_LAVES | BCC_A2+C15_LAVES+HCP_A3 |
| Nb9.375Mo56.25Ta12.5Hf21.875                |          2722 |     201 |  0.349 |          2411 |                312 |         1417 |            994 | C15_LAVES            | BCC_A2+C15_LAVES   | BCC_A2+C15_LAVES        |
| Ti9.375Nb3.125Mo65.625Hf21.875              |          2681 |     188 |  0.334 |          2355 |                275 |         1605 |            750 | C15_LAVES            | BCC_A2+C15_LAVES   | BCC_A2+C15_LAVES        |
| Ti15.625Zr15.625Mo56.25Ta12.5               |          2595 |     178 |  0.326 |          2042 |                553 |         1463 |            579 | C15_LAVES            | BCC_A2+C15_LAVES   | BCC_A2+C15_LAVES        |
| Ti6.25Zr12.5Mo50Ta28.125Hf3.125             |          2580 |     189 |  0.332 |          2167 |                572 |         1423 |            744 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2+C15_LAVES      |
| Zr25Nb18.75Mo43.75Ta12.5                    |          2542 |     155 |  0.302 |          1952 |                638 |         1764 |            188 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2+C15_LAVES      |
| Zr18.75Mo40.625Ta40.625                     |          2492 |     175 |  0.318 |          2042 |                734 |         1805 |            238 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Zr28.125Nb12.5Mo40.625Ta18.75               |          2419 |     145 |  0.29  |          1939 |                638 |         1839 |            100 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2+C15_LAVES      |
| Zr15.625Mo40.625Ta34.375Hf9.375             |          2399 |     161 |  0.307 |          2148 |                575 |         1605 |            544 | BCC_A2#2             | BCC_A2#2           | BCC_A2+C15_LAVES+HCP_A3 |
| Zr18.75Nb31.25Mo40.625Ta9.375               |          2349 |     164 |  0.308 |          2070 |                572 |         1633 |            438 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Zr9.375Nb6.25Mo43.75Ta34.375Hf6.25          |          2342 |     184 |  0.322 |          2336 |                484 |         1389 |            947 | BCC_A2#2             | BCC_A2#2           | BCC_A2+C15_LAVES+HCP_A3 |
| Ti25Zr21.875Mo53.125                        |          2320 |     138 |  0.288 |          1955 |                400 |         1555 |            400 | C15_LAVES            | BCC_A2+C15_LAVES   | BCC_A2+C15_LAVES        |
| Zr18.75Mo37.5Ta34.375Hf9.375                |          2316 |     152 |  0.297 |          2108 |                572 |         1689 |            419 | BCC_A2#2             | BCC_A2#2           | BCC_A2+C15_LAVES+HCP_A3 |
| Zr28.125Nb25Mo37.5Ta9.375                   |          2258 |     139 |  0.284 |          1955 |                581 |         1789 |            166 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Zr12.5Nb9.375Mo40.625Ta37.5                 |          2242 |     184 |  0.32  |          2277 |                562 |         1561 |            716 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Ti9.375Zr25Mo37.5Ta28.125                   |          2211 |     140 |  0.284 |          1967 |                603 |         1727 |            241 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Ti9.375Zr12.5Nb25Mo43.75Ta9.375             |          2163 |     173 |  0.316 |          2180 |                466 |         1367 |            812 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Ti28.125Zr21.875Mo50                        |          2161 |     130 |  0.28  |          1952 |                369 |         1475 |            477 | C15_LAVES            | BCC_A2+C15_LAVES   | BCC_A2+C15_LAVES        |
| Ti12.5Zr12.5Nb6.25Mo43.75Ta9.375Hf15.625    |          2133 |     136 |  0.282 |          2114 |                369 |         1257 |            857 | C15_LAVES            | BCC_A2             | BCC_A2#2+C15_LAVES      |
| Zr9.375Mo34.375Ta37.5Hf18.75                |          2091 |     151 |  0.294 |          2267 |                475 |         1377 |            891 | BCC_A2#2             | BCC_A2+HCP_A3      | BCC_A2+C15_LAVES+HCP_A3 |
| Zr28.125Nb37.5Mo34.375                      |          2081 |     131 |  0.275 |          1964 |                534 |         1767 |            197 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Ti9.375Zr21.875Nb18.75Mo37.5Ta6.25Hf6.25    |          2056 |     129 |  0.274 |          2020 |                438 |         1498 |            522 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Zr12.5Mo34.375Ta53.125                      |          2045 |     175 |  0.308 |          2283 |                619 |         1648 |            634 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Nb28.125Mo40.625Hf31.25                     |          2037 |     146 |  0.292 |          2289 |                238 |         1285 |           1004 | HCP_A3               | BCC_A2+HCP_A3      | BCC_A2+C15_LAVES+HCP_A3 |
| Ti3.125Zr31.25Nb31.25Mo34.375               |          2002 |     121 |  0.263 |          1939 |                497 |         1752 |            188 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Ti15.625Zr25Mo34.375Ta25                    |          1993 |     128 |  0.273 |          1970 |                528 |         1617 |            353 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Zr9.375Nb28.125Mo37.5Hf25                   |          1966 |     131 |  0.274 |          2189 |                281 |         1314 |            875 | HCP_A3               | BCC_A2+HCP_A3      | BCC_A2+C15_LAVES+HCP_A3 |
| Zr28.125Nb34.375Mo31.25Ta6.25               |          1935 |     125 |  0.266 |          1989 |                531 |         1767 |            222 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Ti12.5Zr18.75Mo31.25Ta37.5                  |          1908 |     141 |  0.28  |          2055 |                591 |         1620 |            434 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Ti9.375Zr31.25Nb12.5Mo31.25Ta15.625         |          1889 |     116 |  0.256 |          1955 |                481 |         1702 |            253 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Zr15.625Nb12.5Mo28.125Ta43.75               |          1882 |     157 |  0.294 |          2233 |                578 |         1661 |            572 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Nb15.625Mo34.375Ta28.125Hf21.875            |          1871 |     162 |  0.306 |          2452 |                316 |         1164 |           1288 | HCP_A3               | BCC_A2             | BCC_A2+HCP_A3           |
| Zr21.875Nb40.625Mo31.25Hf6.25               |          1860 |     126 |  0.268 |          2073 |                431 |         1639 |            434 | BCC_A2#2             | BCC_A2#2           | BCC_A2+HCP_A3           |
| Ti9.375Nb31.25Mo50Hf9.375                   |          1826 |     191 |  0.336 |          2502 |                181 |          933 |           1569 | C15_LAVES            | BCC_A2             | BCC_A2                  |
| Ti3.125Zr18.75Nb9.375Mo28.125Ta28.125Hf12.5 |          1819 |     127 |  0.27  |          2133 |                450 |         1592 |            541 | BCC_A2#2             | BCC_A2#2           | BCC_A2+HCP_A3           |
| Ti25Mo65.625Hf9.375                         |          1808 |     191 |  0.34  |          2423 |                197 |          855 |           1569 | C15_LAVES            | BCC_A2             | BCC_A2                  |
| Ti18.75Zr9.375Mo40.625Ta31.25               |          1791 |     164 |  0.303 |          2230 |                472 |         1251 |            978 | BCC_A2#2             | BCC_A2             | BCC_A2#2                |
| Zr31.25Nb28.125Mo25Ta15.625                 |          1784 |     120 |  0.262 |          2014 |                503 |         1805 |            209 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Ti9.375Zr25Mo25Ta40.625                     |          1782 |     127 |  0.268 |          2023 |                572 |         1780 |            244 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Zr21.875Nb31.25Mo25Ta21.875                 |          1772 |     134 |  0.272 |          2120 |                522 |         1683 |            438 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Zr37.5Nb34.375Mo28.125                      |          1769 |     109 |  0.248 |          1948 |                444 |         1773 |            175 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Zr6.25Mo37.5Ta56.25                         |          1763 |     189 |  0.31  |          2611 |                394 |         1333 |           1278 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Nb46.875Mo37.5Hf15.625                      |          1756 |     165 |  0.306 |          2477 |                188 |         1127 |           1350 | HCP_A3               | BCC_A2             | BCC_A2+HCP_A3           |
| Zr12.5Mo25Ta62.5                            |          1742 |     165 |  0.298 |          2317 |                616 |         1670 |            647 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Zr6.25Nb40.625Mo37.5Ta15.625                |          1741 |     190 |  0.33  |          2586 |                222 |         1198 |           1388 | BCC_A2#2             | BCC_A2             | BCC_A2#2                |
| Zr31.25Nb18.75Mo21.875Ta28.125              |          1722 |     120 |  0.262 |          2042 |                512 |         1848 |            194 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Nb15.625Mo34.375Ta37.5Hf12.5                |          1686 |     176 |  0.306 |          2652 |                241 |          998 |           1653 | HCP_A3               | BCC_A2             | BCC_A2                  |
| Zr31.25Nb43.75Mo25                          |          1676 |     112 |  0.252 |          1998 |                466 |         1770 |            228 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Zr6.25Nb3.125Mo34.375Ta56.25                |          1665 |     183 |  0.304 |          2620 |                381 |         1320 |           1300 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Ti28.125Mo46.875Ta9.375Hf15.625             |          1649 |     145 |  0.29  |          2289 |                247 |         1033 |           1256 | C15_LAVES            | BCC_A2             | BCC_A2                  |
| Ti9.375Zr12.5Nb15.625Mo25Ta25Hf12.5         |          1619 |     128 |  0.27  |          2186 |                400 |         1398 |            788 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2+HCP_A3         |
| Ti28.125Nb9.375Mo46.875Hf15.625             |          1612 |     142 |  0.288 |          2267 |                219 |         1014 |           1253 | C15_LAVES            | BCC_A2             | BCC_A2                  |
| Ti9.375Nb37.5Mo46.875Hf6.25                 |          1604 |     195 |  0.34  |          2561 |                141 |          817 |           1744 | C15_LAVES            | BCC_A2             | BCC_A2                  |
| Zr3.125Mo25Ta59.375Hf12.5                   |          1601 |     165 |  0.302 |          2577 |                400 |         1242 |           1334 | HCP_A3               | BCC_A2             | BCC_A2+HCP_A3           |
| Zr25Nb53.125Mo21.875                        |          1561 |     117 |  0.253 |          2077 |                450 |         1667 |            409 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Zr12.5Nb50Mo25Ta12.5                        |          1560 |     148 |  0.286 |          2364 |                341 |         1414 |            950 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Zr21.875Nb56.25Mo21.875                     |          1558 |     123 |  0.26  |          2123 |                434 |         1614 |            509 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Zr21.875Nb43.75Mo18.75Ta15.625              |          1538 |     127 |  0.266 |          2164 |                447 |         1614 |            550 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Ti9.375Zr25Nb37.5Mo25Hf3.125                |          1531 |     106 |  0.244 |          2020 |                400 |         1586 |            434 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Zr6.25Mo28.125Ta65.625                      |          1515 |     178 |  0.298 |          2620 |                422 |         1348 |           1272 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Zr6.25Nb46.875Mo25Hf21.875                  |          1515 |     125 |  0.265 |          2289 |                231 |         1392 |            897 | HCP_A3               | BCC_A2+HCP_A3      | BCC_A2+HCP_A3           |
| Nb50Mo25Hf25                                |          1471 |     135 |  0.279 |          2370 |                188 |         1392 |            978 | HCP_A3               | BCC_A2+HCP_A3      | BCC_A2+HCP_A3           |
| Zr12.5Mo15.625Ta71.875                      |          1417 |     154 |  0.287 |          2333 |                631 |         1689 |            644 | BCC_A2#2             | BCC_A2#2           | BCC_A2+HCP_A3           |
| Zr9.375Mo18.75Ta71.875                      |          1414 |     164 |  0.292 |          2452 |                562 |         1545 |            906 | BCC_A2#2             | BCC_A2#2           | BCC_A2+HCP_A3           |
| Zr18.75Nb56.25Mo15.625Ta9.375               |          1389 |     127 |  0.266 |          2242 |                375 |         1498 |            744 | BCC_A2#2             | BCC_A2#2           | BCC_A2#2                |
| Zr12.5Mo12.5Ta75                            |          1339 |     154 |  0.29  |          2333 |                641 |         1695 |            638 | BCC_A2#2             | BCC_A2#2           | BCC_A2+HCP_A3           |
| Nb12.5Mo18.75Ta53.125Hf15.625               |          1269 |     152 |  0.286 |          2673 |                281 |         1214 |           1459 | HCP_A3               | BCC_A2             | BCC_A2+HCP_A3           |
| Ti3.125Nb53.125Mo21.875Ta6.25Hf15.625       |          1205 |     136 |  0.272 |          2470 |                175 |         1251 |           1219 | HCP_A3               | BCC_A2             | BCC_A2+HCP_A3           |

## Shortlist alloys that are single BCC at 1000 C (1273 K), highest sigma_y first

Stricter than the feasibility criterion: these need no second phase at 1000 C in equilibrium.

| Alloy                                    |   sigma_y_MPa |   E_GPa |   Pugh |   T_solidus_K |   freezing_range_K |   T_solvus_K |   bcc_window_K | first_second_phase   | phases_1273K   | phases_1073K       | single_bcc_1073K   |
|:-----------------------------------------|--------------:|--------:|-------:|--------------:|-------------------:|-------------:|---------------:|:---------------------|:---------------|:-------------------|:-------------------|
| Ti12.5Zr12.5Nb6.25Mo43.75Ta9.375Hf15.625 |          2133 |     136 |  0.282 |          2114 |                369 |         1257 |            857 | C15_LAVES            | BCC_A2         | BCC_A2#2+C15_LAVES | False              |
| Ti9.375Nb31.25Mo50Hf9.375                |          1826 |     191 |  0.336 |          2502 |                181 |          933 |           1569 | C15_LAVES            | BCC_A2         | BCC_A2             | True               |
| Ti25Mo65.625Hf9.375                      |          1808 |     191 |  0.34  |          2423 |                197 |          855 |           1569 | C15_LAVES            | BCC_A2         | BCC_A2             | True               |
| Ti18.75Zr9.375Mo40.625Ta31.25            |          1791 |     164 |  0.303 |          2230 |                472 |         1251 |            978 | BCC_A2#2             | BCC_A2         | BCC_A2#2           | False              |
| Nb46.875Mo37.5Hf15.625                   |          1756 |     165 |  0.306 |          2477 |                188 |         1127 |           1350 | HCP_A3               | BCC_A2         | BCC_A2+HCP_A3      | False              |
| Zr6.25Nb40.625Mo37.5Ta15.625             |          1741 |     190 |  0.33  |          2586 |                222 |         1198 |           1388 | BCC_A2#2             | BCC_A2         | BCC_A2#2           | False              |
| Nb15.625Mo34.375Ta37.5Hf12.5             |          1686 |     176 |  0.306 |          2652 |                241 |          998 |           1653 | HCP_A3               | BCC_A2         | BCC_A2             | True               |
| Ti28.125Mo46.875Ta9.375Hf15.625          |          1649 |     145 |  0.29  |          2289 |                247 |         1033 |           1256 | C15_LAVES            | BCC_A2         | BCC_A2             | True               |
| Ti28.125Nb9.375Mo46.875Hf15.625          |          1612 |     142 |  0.288 |          2267 |                219 |         1014 |           1253 | C15_LAVES            | BCC_A2         | BCC_A2             | True               |
| Ti9.375Nb37.5Mo46.875Hf6.25              |          1604 |     195 |  0.34  |          2561 |                141 |          817 |           1744 | C15_LAVES            | BCC_A2         | BCC_A2             | True               |
| Zr3.125Mo25Ta59.375Hf12.5                |          1601 |     165 |  0.302 |          2577 |                400 |         1242 |           1334 | HCP_A3               | BCC_A2         | BCC_A2+HCP_A3      | False              |
| Nb12.5Mo18.75Ta53.125Hf15.625            |          1269 |     152 |  0.286 |          2673 |                281 |         1214 |           1459 | HCP_A3               | BCC_A2         | BCC_A2+HCP_A3      | False              |
| Ti3.125Nb53.125Mo21.875Ta6.25Hf15.625    |          1205 |     136 |  0.272 |          2470 |                175 |         1251 |           1219 | HCP_A3               | BCC_A2         | BCC_A2+HCP_A3      | False              |

Of the 71 shortlist alloys, 11 contain Laves at 1000 C and 19 at 800 C; 17 contain HCP at 800 C.


## Phase that ends the single-BCC field, all alloys

| first_second_phase   |   alloys |
|:---------------------|---------:|
| BCC_A2#2             |      517 |
| HCP_A3               |      327 |
| C15_LAVES            |       97 |
| none above 700 K     |       58 |
| C15_LAVES+HCP_A3     |        1 |

18 alloys have single-BCC grid points below their solvus (re-entrant single phase); see column single_bcc_points_below_solvus.

