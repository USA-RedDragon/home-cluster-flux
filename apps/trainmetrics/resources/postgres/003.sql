SET ROLE trainmetrics;
BEGIN;
ALTER TABLE public.artifacts DROP CONSTRAINT IF EXISTS artifacts_uri_check;
ALTER TABLE public.artifacts ADD CONSTRAINT artifacts_uri_check CHECK (
    uri COLLATE "C" ~ $uri$^[a-zA-Z][a-zA-Z0-9+.-]*:([a-zA-Z0-9._~!$&'()*+,;=:@/\[\]-]|%[a-fA-F0-9]{2})+$$uri$
    AND uri !~ '^[^:]+://[^/]*@'
);
COMMIT;
RESET ROLE;
