-- After 005.sql, as trainmetrics or a role allowed to SET ROLE trainmetrics.
BEGIN;
SET LOCAL ROLE trainmetrics;
CREATE TABLE IF NOT EXISTS public.checkpoint_health (
    run_id integer NOT NULL REFERENCES public.runs(id),
    step bigint NOT NULL CHECK (step >= 0),
    metric text NOT NULL CHECK (metric <> ''),
    value double precision NOT NULL CHECK (value BETWEEN 0 AND 1),
    details jsonb NOT NULL DEFAULT '{}' CHECK (jsonb_typeof(details) = 'object'),
    PRIMARY KEY (run_id, step, metric)
);
GRANT SELECT ON public.checkpoint_health TO trainmetrics_reader;
COMMIT;
