-- Permisos de la Data API (anon / authenticated / service_role) en proyectos nuevos de Supabase.
--
-- Las migraciones anteriores se escribieron con el modelo de Supabase en que toda tabla
-- nueva de `public` quedaba con todos los permisos para anon, authenticated y service_role
-- (RLS es la barrera) y solo revocan casos puntuales. Los proyectos nuevos ya no dan esos
-- permisos por defecto: en DEXCO (mrvanelpakjniainxuae, creado 2026-12-22) las 16 tablas
-- quedaron sin SELECT, incluso para service_role ("permission denied for table …"), y
-- fallaban el sitio, el admin, site-sync, la Edge Function admin-users y los respaldos.
--
-- Deja los mismos permisos que tiene FANALCA (modelo anterior). Idempotente: en un
-- proyecto creado con el modelo anterior no cambia nada. RLS sigue activo en todas las tablas.

grant select, insert, update, delete on all tables in schema public to anon, authenticated, service_role;
grant usage, select on all sequences in schema public to anon, authenticated, service_role;
grant execute on all functions in schema public to service_role;

-- Restricciones explícitas de migraciones anteriores, re-aplicadas sobre el grant general
revoke all on public.author_names, public.maintenance_schedule, public.maintenance_agenda from anon, authenticated;
grant select on public.author_names, public.maintenance_schedule, public.maintenance_agenda to anon, authenticated;
revoke insert, update, delete on public.user_admin_log from anon, authenticated;
revoke insert, delete on public.site_settings from anon, authenticated;

-- Objetos que creen migraciones futuras: mismo modelo (cada migración revoca lo que no quiera exponer)
alter default privileges for role postgres in schema public
  grant select, insert, update, delete on tables to anon, authenticated, service_role;
alter default privileges for role postgres in schema public
  grant usage, select on sequences to anon, authenticated, service_role;
alter default privileges for role postgres in schema public
  grant execute on functions to anon, authenticated, service_role;
