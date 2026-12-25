-- Team performance
SELECT team,
       COUNT(*) AS total,
       SUM(CASE WHEN status = 'Resolved' THEN 1 ELSE 0 END) AS resolved,
       SUM(CASE WHEN status <> 'Resolved' THEN 1 ELSE 0 END) AS backlog,
       ROUND(100.0 * SUM(CASE WHEN resolution_hours <= sla_hours THEN 1 ELSE 0 END)
             / SUM(CASE WHEN status = 'Resolved' THEN 1 ELSE 0 END), 1) AS sla_pct,
       ROUND(AVG(csat), 2) AS avg_csat
FROM tickets GROUP BY team ORDER BY sla_pct DESC;

-- Priority distribution and resolution time
SELECT priority, COUNT(*) AS tickets, ROUND(AVG(resolution_hours), 1) AS avg_hours
FROM tickets GROUP BY priority
ORDER BY CASE priority WHEN 'Critical' THEN 1 WHEN 'High' THEN 2 WHEN 'Medium' THEN 3 ELSE 4 END;
