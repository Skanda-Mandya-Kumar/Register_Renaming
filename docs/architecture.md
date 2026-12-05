# Architecture

Decode → RAT source lookup → free-list allocation → speculative RAT → retirement / reverse rollback

Physical register allocation removes WAR/WAW dependencies while retaining RAW source tags. Retirement reclaims the previous mapping; reverse-order squash restores speculative mappings. x0 is immutable. Checkpoint is a count of currently pending entries, not a persistent branch ID.
