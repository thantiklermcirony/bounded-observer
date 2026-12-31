-- Population variance over the current and preceding physical row.
-- Input: readings(series_id, i, raw_x) with a unique order within each series.
WITH typed AS (
  SELECT series_id, i, CAST(raw_x AS DOUBLE) AS x FROM readings
),
paired AS (
  SELECT series_id, i, x,
         LAG(x) OVER (PARTITION BY series_id ORDER BY i) AS previous_x
  FROM typed
)
SELECT series_id, i,
       CASE
         WHEN x IS NULL AND previous_x IS NULL THEN CAST(NULL AS DOUBLE)
         WHEN x IS NULL OR previous_x IS NULL THEN CAST(0 AS DOUBLE)
         ELSE ((x - previous_x) / 2.0) * ((x - previous_x) / 2.0)
       END AS pair_variance
FROM paired
ORDER BY series_id, i;
