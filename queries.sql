-- ============================================================
-- Cricket Data Analysis - SQL Queries
-- Author: Prasanna Kumar Malapati
-- ============================================================

-- ============================================================
-- 1. Create the main table
-- ============================================================
CREATE TABLE IF NOT EXISTS cricket_stats (
    player_id     INT PRIMARY KEY,
    player        VARCHAR(100),
    team          VARCHAR(100),
    matches       INT,
    innings       INT,
    runs          INT,
    balls_faced   INT,
    strike_rate   DECIMAL(6,2),
    batting_avg   DECIMAL(6,2),
    wickets       INT,
    overs_bowled  DECIMAL(6,1),
    runs_conceded INT,
    economy_rate  DECIMAL(6,2),
    bowling_avg   DECIMAL(6,2),
    format        VARCHAR(20)   -- e.g. T20, ODI, Test
);

-- ============================================================
-- 2. Top 10 Run Scorers (Overall)
-- ============================================================
SELECT
    player,
    team,
    SUM(runs)        AS total_runs,
    AVG(batting_avg) AS avg_batting_average,
    AVG(strike_rate) AS avg_strike_rate
FROM cricket_stats
GROUP BY player, team
ORDER BY total_runs DESC
LIMIT 10;

-- ============================================================
-- 3. Top Wicket Takers
-- ============================================================
SELECT
    player,
    team,
    SUM(wickets)      AS total_wickets,
    AVG(economy_rate) AS avg_economy,
    AVG(bowling_avg)  AS avg_bowling_average
FROM cricket_stats
WHERE wickets > 0
GROUP BY player, team
ORDER BY total_wickets DESC
LIMIT 10;

-- ============================================================
-- 4. Performance by Format (T20 / ODI / Test)
-- ============================================================
SELECT
    format,
    COUNT(DISTINCT player) AS players,
    AVG(runs)              AS avg_runs,
    AVG(strike_rate)       AS avg_strike_rate,
    AVG(wickets)           AS avg_wickets,
    AVG(economy_rate)      AS avg_economy
FROM cricket_stats
GROUP BY format
ORDER BY avg_runs DESC;

-- ============================================================
-- 5. Best All-Rounders (runs > 500 AND wickets > 20)
-- ============================================================
SELECT
    player,
    team,
    SUM(runs)    AS total_runs,
    SUM(wickets) AS total_wickets,
    AVG(strike_rate)  AS avg_sr,
    AVG(economy_rate) AS avg_economy
FROM cricket_stats
GROUP BY player, team
HAVING total_runs > 500 AND total_wickets > 20
ORDER BY total_runs DESC;

-- ============================================================
-- 6. Players with Strike Rate Above Average (Batting KPI)
-- ============================================================
SELECT
    player,
    team,
    runs,
    strike_rate
FROM cricket_stats
WHERE strike_rate > (SELECT AVG(strike_rate) FROM cricket_stats)
ORDER BY strike_rate DESC;

-- ============================================================
-- 7. Economy Rate Buckets (Bowling Efficiency)
-- ============================================================
SELECT
    player,
    team,
    economy_rate,
    CASE
        WHEN economy_rate < 6  THEN 'Excellent'
        WHEN economy_rate < 8  THEN 'Good'
        WHEN economy_rate < 10 THEN 'Average'
        ELSE 'Expensive'
    END AS economy_category
FROM cricket_stats
WHERE wickets > 0
ORDER BY economy_rate ASC;

-- ============================================================
-- 8. Team-level Aggregated KPIs
-- ============================================================
SELECT
    team,
    SUM(runs)             AS team_total_runs,
    SUM(wickets)          AS team_total_wickets,
    AVG(batting_avg)      AS team_batting_avg,
    AVG(bowling_avg)      AS team_bowling_avg,
    AVG(economy_rate)     AS team_economy_rate
FROM cricket_stats
GROUP BY team
ORDER BY team_total_runs DESC;
