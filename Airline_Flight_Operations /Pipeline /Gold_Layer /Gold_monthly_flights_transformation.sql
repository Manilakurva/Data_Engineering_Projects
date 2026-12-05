CREATE OR REFRESH MATERIALIZED VIEW gold_monthly_flights AS
SELECT DATE_TRUNC('MONTH', flight_date)                         AS flight_month,
       COUNT(*)                                                AS flights,
       SUM(passengers)                                         AS passengers,
       ROUND(SUM(passengers) * 100.0 / SUM(seat_capacity), 1)  AS load_factor_pct,
       SUM(ticket_revenue)                                     AS ticket_revenue,
       SUM(CASE WHEN delay_category <> 'On Time' THEN 1 ELSE 0 END) AS delayed_flights
FROM workspace.default.silver_flights_clean
GROUP BY DATE_TRUNC('MONTH', flight_date);

