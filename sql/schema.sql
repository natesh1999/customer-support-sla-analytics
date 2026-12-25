-- Star schema: one fact table and two dimension tables, plus a reporting view.
CREATE TABLE dim_team (team_id INTEGER PRIMARY KEY, team TEXT UNIQUE);
INSERT INTO dim_team (team) SELECT DISTINCT team FROM raw_tickets ORDER BY team;

CREATE TABLE dim_priority (priority_id INTEGER PRIMARY KEY, priority TEXT UNIQUE, sla_hours INTEGER);
INSERT INTO dim_priority (priority, sla_hours)
SELECT DISTINCT priority, sla_hours FROM raw_tickets ORDER BY sla_hours;

CREATE TABLE fact_ticket AS
SELECT r.ticket_id, substr(r.created_at, 1, 7) AS month, t.team_id, p.priority_id, r.status,
       r.resolution_hours, r.csat,
       CASE WHEN r.status = 'Resolved' THEN r.resolution_hours <= r.sla_hours END AS sla_met
FROM raw_tickets r
JOIN dim_team t ON t.team = r.team
JOIN dim_priority p ON p.priority = r.priority;

CREATE VIEW ticket_view AS
SELECT f.*, t.team, p.priority, p.sla_hours
FROM fact_ticket f
JOIN dim_team t USING (team_id)
JOIN dim_priority p USING (priority_id);
