-- PostgreSQL
SELECT id, status, updated_at
FROM tasks
WHERE status = 'IN_PROGRESS'
  AND updated_at < CURRENT_TIMESTAMP - INTERVAL '10 minutes';

-- MS SQL Server
SELECT id, status, updated_at
FROM tasks
WHERE status = 'IN_PROGRESS'
  AND updated_at < DATEADD(MINUTE, -10, GETDATE());
