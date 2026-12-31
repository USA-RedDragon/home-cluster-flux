-- CNPG bootstraps as postgres. Keep the application role out of the cron schema.
GRANT USAGE ON SCHEMA nuq TO firecrawl;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA nuq TO firecrawl;
GRANT USAGE ON ALL SEQUENCES IN SCHEMA nuq TO firecrawl;
