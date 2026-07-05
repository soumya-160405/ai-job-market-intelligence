USE ai_job_market;


-- Query 1: Total Number of Jobs
SELECT COUNT(*) AS total_jobs
FROM jobs;

-- Query 2: Total Number of Companies
SELECT COUNT(DISTINCT companyName) AS total_companies
FROM jobs;

-- Query 3: Total Number of Hiring Cities
SELECT COUNT(DISTINCT clean_location) AS total_cities
FROM jobs;

-- Query 4: Top 10 Hiring Cities
SELECT
    clean_location,
    COUNT(*) AS total_jobs
FROM jobs
GROUP BY clean_location
ORDER BY total_jobs DESC
LIMIT 10;

-- Query 5: Top 10 Hiring Companies
SELECT
    companyName,
    COUNT(*) AS total_jobs
FROM jobs
GROUP BY companyName
ORDER BY total_jobs DESC
LIMIT 10;            