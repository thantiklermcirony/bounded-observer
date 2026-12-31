-- Replace readings with your table. Each (series_id, i) must be unique.
WITH readings(series_id, i, raw_x) AS (
  VALUES
    ('base', 1, 0), ('base', 2, 1), ('base', 3, 1),
    ('up', 1, 4503599627370496), ('up', 2, 4503599627370497),
    ('up', 3, 4503599627370497),
    ('down', 1, 4503599627370497), ('down', 2, 4503599627370496),
    ('down', 3, 4503599627370496),
    ('flat', 1, 4503599627370497), ('flat', 2, 4503599627370497),
    ('flat', 3, 4503599627370497),
    ('gaps', 1, 4503599627370496), ('gaps', 2, NULL),
    ('gaps', 3, NULL), ('gaps', 4, 4503599627370497),
    ('gaps', 5, 4503599627370498)
),
typed AS (
  SELECT series_id, i, CAST(raw_x AS DOUBLE) AS x FROM readings
),
paired AS (
  SELECT series_id, i, x,
         LAG(x) OVER (PARTITION BY series_id ORDER BY i) AS previous_x,
         VAR_POP(x) OVER (
           PARTITION BY series_id ORDER BY i
           ROWS BETWEEN 1 PRECEDING AND CURRENT ROW
         ) AS native_variance
  FROM typed
)
SELECT series_id, i, x, native_variance,
       CASE
         WHEN x IS NULL AND previous_x IS NULL THEN CAST(NULL AS DOUBLE)
         WHEN x IS NULL OR previous_x IS NULL THEN CAST(0 AS DOUBLE)
         ELSE ((x - previous_x) / 2.0) * ((x - previous_x) / 2.0)
       END AS pair_variance
FROM paired
ORDER BY series_id, i;
