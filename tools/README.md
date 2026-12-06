# DIP post renderer

Renders a 1080 x 1080 Instagram post in the DIP layout from a small JSON spec.

    python3 tools/render_post.py spec.json posts/2026-12-topic-name.png

See the docstring in `render_post.py` for the spec fields and the three layouts
(qa, myth, steps). `logo.png` is the master DIP logo; `fonts/` holds Figtree (SIL Open Font License).
Brand rules: DIP design system README.

## Reels

    python3 tools/render_reel.py spec.json reels/2026-12-reel-topic-name.mp4

Same spec as posts, plus optional `pool` ("green" or "cloudy") for a pool whose water clears
during the answer. 15 s, 1080 x 1920, 30 fps, with an original generated music track (no licence needed).
Needs ffmpeg and numpy. Prints whether the answer card stays clear of Instagram's bottom overlay.

## Stories

    python3 tools/render_story.py spec.json stories/story-2026-12-topic-name.png

Layouts: `alert` (a feed post shown large with "POSTIM I RI", published about 2 hours after the post)
and `tip` (one fact on one screen). 1080 x 1920; content stays clear of Instagram's top and bottom controls.
