SET ROLE trainmetrics;
BEGIN;

ALTER TABLE public.runs RENAME COLUMN lane TO group_name;
ALTER TABLE public.runs ALTER COLUMN group_name DROP NOT NULL;

ALTER TABLE public.evals DROP CONSTRAINT evals_pkey;
UPDATE public.evals SET
    opponent = opponent || '/' || mode,
    details = details || jsonb_build_object('opponent', opponent, 'mode', mode);
ALTER TABLE public.evals RENAME COLUMN opponent TO name;
ALTER TABLE public.evals DROP COLUMN mode;
ALTER TABLE public.evals RENAME COLUMN score TO value;
ALTER TABLE public.evals RENAME COLUMN games TO n;
ALTER TABLE public.evals ADD CHECK (n >= 0), ADD PRIMARY KEY (run_id, step, name);

-- RESTART is transactional. A rollback must undo the following nextval too.
CREATE FUNCTION public.sync_metric_sequence() RETURNS void
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, pg_temp AS $$
DECLARE
    high_water smallint;
BEGIN
    SELECT max(id) INTO high_water FROM public.metrics;
    IF high_water > 0 AND EXISTS (
        SELECT FROM public.metrics_id_seq
        WHERE high_water > last_value OR (high_water = last_value AND NOT is_called)
    ) THEN
        EXECUTE format('ALTER SEQUENCE public.metrics_id_seq RESTART WITH %s', high_water);
        PERFORM nextval('public.metrics_id_seq');
    END IF;
END;
$$;

COMMIT;
REVOKE EXECUTE ON FUNCTION public.sync_metric_sequence() FROM PUBLIC;
RESET ROLE;
