SET ROLE trainmetrics;
ALTER TABLE public.runs ADD COLUMN IF NOT EXISTS last_point_at timestamptz;
RESET ROLE;
