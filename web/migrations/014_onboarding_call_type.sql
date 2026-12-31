-- Migration 014: add the Onboarding call meeting type.
-- The label matches HubSpot's "Onboarding call" activity type (compared case-insensitively).

INSERT INTO meeting_types (id, label, scoreable, sort_order) VALUES
  ('onboarding', 'Onboarding call', false, 0)
ON CONFLICT (id) DO NOTHING;
