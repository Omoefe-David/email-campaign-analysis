-- Query 1: Top Campaigns by Open Rate
SELECT 
  campaign_name,
  ROUND(AVG(emails_opened * 100.0 / emails_sent), 2) AS avg_open_rate,
  ROUND(AVG(links_clicked * 100.0 / emails_sent), 2) AS avg_ctr
FROM email_campaigns
GROUP BY campaign_name
ORDER BY avg_open_rate DESC;

-- Query 2: Performance by Audience Segment
SELECT 
  segment,
  COUNT(campaign_id) AS total_campaigns,
  ROUND(AVG(emails_opened * 100.0 / emails_sent), 2) AS avg_open_rate,
  ROUND(AVG(links_clicked * 100.0 / emails_sent), 2) AS avg_ctr
FROM email_campaigns
GROUP BY segment
ORDER BY avg_open_rate DESC;

-- Query 3: Highest Volume Campaigns
SELECT 
  campaign_name,
  SUM(emails_sent) AS total_sent,
  SUM(emails_opened) AS total_opened,
  SUM(links_clicked) AS total_clicks
FROM email_campaigns
GROUP BY campaign_name
ORDER BY total_sent DESC;

-- Query 4: Unsubscribe Risk Analysis
SELECT 
  campaign_name,
  segment,
  ROUND(unsubscribes * 100.0 / emails_sent, 2) AS unsubscribe_rate,
  ROUND(bounces * 100.0 / emails_sent, 2) AS bounce_rate
FROM email_campaigns
ORDER BY unsubscribe_rate DESC
LIMIT 5;
