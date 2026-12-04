# Capturing a post's image

Default: save every filed post's image or GIF permanently and show it inside its entry,
credited, unless the owner's privacy decisions say otherwise (`_config/privacy.md`).

1. Get the image URL from the post page in the browser at triage time (stage 01). Social CDNs
   often refuse cloud networks and cross-origin canvas reads.
2. Download it from a network the CDN accepts: the cloud if it works, else
   `{{REMOTE_MACHINE}}` with a plain HTTP GET of that exact URL into `{{REMOTE_WORKDIR}}`.
   Triggering a download from page JavaScript is usually refused by safety classifiers; do
   not retry it.
3. When the post's image is the cover of a linked article, fetch the article's `og:image`
   original instead; it is higher resolution.
4. Save to `{{IMAGE_DIR}}/YYYY-MM-DD-author-topic.<ext>`. For a GIF, also save the last frame
   as PNG.
5. Reference it from the capture, the Notes line and the bundle. Stage 04 embeds it in the
   summary; stage 08 copies it to the site's image folder.
