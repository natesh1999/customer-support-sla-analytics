-- name: team_scorecard
-- Volume, backlog, SLA and satisfaction by team, ranked by SLA
SELECT team, COUNT(*) AS tickets,
       SUM(status <> 'Resolved') AS backlog,
       ROUND(100.0 * AVG(sla_met), 1) AS sla_pct,
       ROUND(AVG(csat), 2) AS avg_csat,
       RANK() OVER (ORDER BY AVG(sla_met) DESC) AS sla_rank
FROM ticket_view GROUP BY team ORDER BY sla_rank;

-- name: monthly_trend
-- Monthly volume, running total, moving average and change
WITH monthly AS (
    SELECT month, COUNT(*) AS tickets, ROUND(100.0 * AVG(sla_met), 1) AS sla_pct
    FROM ticket_view GROUP BY month
)
SELECT month, tickets, sla_pct,
       SUM(tickets) OVER (ORDER BY month) AS running_total,
       ROUND(AVG(tickets) OVER (ORDER BY month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 1) AS moving_avg_3m,
       tickets - LAG(tickets) OVER (ORDER BY month) AS change
FROM monthly ORDER BY month;

-- name: priority_by_team
-- SLA percentage pivot using conditional aggregation
SELECT team,
       ROUND(100.0 * AVG(CASE WHEN priority = 'Critical' THEN sla_met END), 1) AS critical,
       ROUND(100.0 * AVG(CASE WHEN priority = 'High' THEN sla_met END), 1) AS high,
       ROUND(100.0 * AVG(CASE WHEN priority = 'Medium' THEN sla_met END), 1) AS medium,
       ROUND(100.0 * AVG(CASE WHEN priority = 'Low' THEN sla_met END), 1) AS low
FROM ticket_view GROUP BY team ORDER BY team;

-- name: slowest_tickets
-- Three worst SLA overruns per priority
WITH ranked AS (
    SELECT priority, ticket_id, team, resolution_hours, sla_hours,
           ROW_NUMBER() OVER (PARTITION BY priority
                              ORDER BY resolution_hours - sla_hours DESC, ticket_id) AS position
    FROM ticket_view WHERE sla_met = 0
)
SELECT * FROM ranked WHERE position <= 3 ORDER BY sla_hours, position;
