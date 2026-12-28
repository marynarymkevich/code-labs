v1 | basic prompt ("Extract job details...") | level: 9/10 | remote: 10/10 | must_have: 27/33

v2 | added rule: must_have = short concrete technical skills/tools only, no soft skills | level: 9/10 | remote: 10/10 | must_have: 27/33

v3 | softer must_have rule + explicit level rules (0-2y=junior, 2-5y=mid, 5+=senior) | level: 8/10 | remote: 10/10 | must_have: 28/33

v4 | added return 'unknown' if level/years are not mentioned (do not guess) | level: 10/10 | remote: 10/10 | must_have: 29/33

Best version (v4): Telling the model not to guess the level fixed the mistakes on ads with no level mentioned, and keeping skill rules simple raised must_have to 29/33.