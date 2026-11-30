# Randomization and permutation tests
- When analyzing randomly generated experimental variables, use randomization tests: N times, randomly generate a pseudosession for each session, with the variable regenerated according to the probability rule that generated it. E.g. when a stimulus was drawn with block-dependent probabilities, regenerate it from those same block probabilities.
- For variables not randomly generated, prefer stratified permutation tests. E.g. for differences between groups of units measured together, permute each unit's group label *within a session or recording*, so as not to mistake differences between sessions for differences between groups.
- Normalize p-values by (N+1). Take N=10^p - 1, e.g. 9,999, to get round fractions.
- Consider computation time before running tests.

# Caveats
- Simultaneously measured units are not statistically independent.
- Behavioral choices and measured activity are not independent across trials.

# Keep contrasts few
- To avoid lowering statistical power, don't compare between many conditions or groups. For example, use a coarse grouping as the primary test and save the fine-grained grouping for post-hoc analysis.
