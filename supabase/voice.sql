-- Voice notes in team messages (2 Dec). Run once in the Supabase SQL editor.
-- A voice note is a normal message: body holds the words written out (or "Voice note"), plus the audio file and its length.
alter table public.team_messages add column if not exists audio_path text;
alter table public.team_messages add column if not exists audio_secs int check (audio_secs is null or audio_secs between 1 and 300);

-- private audio storage: one folder per team ("<team id>/<file>")
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('keel-voice', 'keel-voice', false, 10485760, array['audio/webm','audio/mp4','audio/mpeg','audio/ogg','audio/aac','audio/x-m4a'])
on conflict (id) do nothing;

-- anyone in the team can play the team's voice notes (who sees which message is still decided by the message rules)
drop policy if exists "keel voice read" on storage.objects;
create policy "keel voice read" on storage.objects for select to authenticated using (
  bucket_id = 'keel-voice' and (public.keel_is_coach(((storage.foldername(name))[1])::uuid) or public.keel_in_team(((storage.foldername(name))[1])::uuid)));
-- staff and players in the team can upload (players only post in their own private thread, enforced on the message)
drop policy if exists "keel voice upload" on storage.objects;
create policy "keel voice upload" on storage.objects for insert to authenticated with check (
  bucket_id = 'keel-voice' and (public.keel_is_coach(((storage.foldername(name))[1])::uuid) or public.keel_in_team(((storage.foldername(name))[1])::uuid)));
drop policy if exists "keel voice delete" on storage.objects;
create policy "keel voice delete" on storage.objects for delete to authenticated using (
  bucket_id = 'keel-voice' and (owner = auth.uid() or public.keel_is_manager(((storage.foldername(name))[1])::uuid)));
