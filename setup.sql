create table public.servers (
  job_id uuid primary key,
  place_id bigint not null check (place_id > 0),
  luck int not null check (luck in (2,4,8,16)),
  players int check (players between 1 and 200),
  expires_at timestamptz not null
);
alter table public.servers enable row level security;
grant select, insert on public.servers to anon;
create policy "read live" on public.servers for select to anon using (expires_at > now());
create policy "share" on public.servers for insert to anon
  with check (expires_at > now() and expires_at <= now() + interval '121 minutes');
