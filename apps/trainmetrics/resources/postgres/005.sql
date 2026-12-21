SET ROLE trainmetrics;
BEGIN;

CREATE FUNCTION public.reject_metric_change() RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
    RAISE EXCEPTION 'metric names are permanent';
END;
$$;
CREATE TRIGGER metrics_permanent BEFORE UPDATE OR DELETE OR TRUNCATE ON public.metrics
FOR EACH STATEMENT EXECUTE FUNCTION public.reject_metric_change();

COMMIT;
RESET ROLE;
