# Old Title Font for YouTube

Firefox extension that swaps YouTube Marquee back to YouTube Sans on youtube.com. It does nothing else.

## Try it

1. Open `about:debugging#/runtime/this-firefox`
2. Click **Load Temporary Add-on** and pick `extension/manifest.json`
3. Refresh YouTube

Temporary add-ons are removed when Firefox restarts.

## Install permanently

1. Run `python build.py`
2. Upload the zip from `dist/` at https://addons.mozilla.org/developers/ and choose **On your own** (unlisted)
3. Download the signed `.xpi` and open it in Firefox

## If something is still in the new font

YouTube changes its markup now and then. Right-click the text, choose **Inspect**, and add its selector to both lists in `extension/title-font.css`. Bump `version` in the manifest before re-uploading.

## Notes

The font is loaded from Google Fonts at runtime and is not bundled here, since its license is restricted.
