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

## Reels, scenes style

    python3 tools/render_reel_scenes.py spec.json reels/2027-03-reel-topic-name.mp4

A second Reel look so Reels do not all feel the same: full-screen colour scenes, one idea per scene, big type
(hook 120-190 px, steps about 104 px, nothing under 64 px), an optional pool that turns from green to blue, and the
generated music (default track, or "music": "summer" for a second, brighter track at 122 bpm). See the docstring for the spec; example: specs/2027-03-reel-hapja-e-pishines-v2.json.

## Vertical templates (tip, split, bigfact, scenes, snowtip)

    python3 tools/render_video.py spec.json tiktok/2027-01-tiktok-topic-name.mp4

The post templates as 15 s videos (tip, checklist, split, bigfact, scenes) and Story tips (storytip in 3 looks, snowtip for winter).
All renderers now use the logos without the tagline (logo-plain.png, logo-disc-plain.png); no "And just swim." line in images or videos. Use a different template for each item in a week. See the docstring; examples: the 29 Dec to 3 Jan specs.
