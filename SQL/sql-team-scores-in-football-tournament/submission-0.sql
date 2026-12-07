-- Write your query below
select team_id, team_name, sum(points) as num_points from  (SELECT m.host_team as team_id, t.team_name as team_name, 
CASE 
    when m.host_goals>m.guest_goals then 3
    when m.host_goals=m.guest_goals then 1
    when  m.host_goals<m.guest_goals then 0
END
as points from matches m, teams t  WHERE t.team_id = m.host_team
UNION ALL 
SELECT m.guest_team as team_id, t.team_name as team_name, 
CASE 
    when m.guest_goals>m.host_goals then 3
    when m.guest_goals=m.host_goals then 1
    when  m.guest_goals<m.host_goals then 0
END
as points from matches m, teams t  WHERE t.team_id = m.guest_team
UNION ALL
SELECT team_id, team_name, 0 AS points
FROM teams)
AS sub
GROUP BY team_id, team_name
ORDER BY num_points DESC, team_id ASC;