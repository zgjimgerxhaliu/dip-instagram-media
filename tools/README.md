# DIP post renderer

Renders a 1080 x 1080 Instagram post in the DIP layout from a small JSON spec.

    python3 tools/render_post.py spec.json posts/2026-12-topic-name.png

See the docstring in `render_post.py` for the spec fields and the three layouts
(qa, myth, steps). `logo.png` is the master DIP logo; `fonts/` holds Figtree (SIL Open Font License).
Brand rules: DIP design system README.
