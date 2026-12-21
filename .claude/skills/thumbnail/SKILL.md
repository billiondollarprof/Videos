---
name: thumbnail
description: Make a YouTube thumbnail (1280 x 720) from Anthony's real photo - background removed only, face and body never changed - in the style of his channel. Use when he asks for a thumbnail, or when a long video is ready to upload.
---

# Thumbnail

## Rules (his, 2026-11-05)
- **Use his real photo.** Remove the background only. Never redraw, retouch, reshape or "enhance"
  his face or body. Image generators spoil faces: they never touch him.
- The thumbnail title is **different from the video title**: a short punchy hook.
- Canva: only by hand, never by sending it a prompt. Canva's tools here can only edit a design
  that already exists, and the only way to make one is an AI brief, so build it in code instead,
  and offer to import the finished image into Canva if he wants to tweak it there.
- Match his channel: bold words on the left (white and yellow, thick dark outline), his face large
  on the right, a bright blue background, a pill with the benefit ("100% FREE" style). His existing
  thumbnails: "STOP UPLOADING FILES TO CHATGPT!", "MORE CHATGPT 100% FREE".
- **The hook copies the shape of his own thumbnails**: "STOP X! USE THIS INSTEAD". It makes people
  curious about what "this" is, and the video title says what it is. Do not give the answer away
  on the thumbnail ("Claude does it for you" is not a hook). He chose this for video 1, 2026-11-05.
- Be exact about verbs. In video 1 Claude moves emails to **Trash** (it does not delete for good)
  and trashes one conversation per call; the big batch uses Gmail's select-all steps. So "STOP
  DELETING EMAILS" (what the viewer does) is safe; "Claude deletes everything" is not.
- Only claim what the video shows. A number on the thumbnail must be a number from the video
  (video 1: "9,700", the count Claude gave on screen).
- Crop so no shirt logo shows.

## Steps
1. His photo comes from Drive ("My Brand Photo"). Never commit it.
2. `python3 ../../pipeline/14_cutout.py photo.jpg cutout.png` (rembg). Look at it on a blue
   background: ceiling, door and curtain must be gone and the outline smooth. If a loose line is
   left, the script already removes disconnected specks; never erase with a rectangle.
3. Use the `Thumb` composition in `pipeline/endcard/src/Root.tsx` (put the cut-out in `public/` as
   `anthony_cutout.png`, change the words in the file): cut-out bottom-aligned on the
   right, head about 60 px from the top, text on the left, pill at the bottom.
4. `npx remotion still src/Root.tsx Thumb ../thumb.png --frame=0`, export a JPG at quality 92
   (YouTube allows up to 2 MB; this comes to about 200 KB).
5. Zoom into the shoulder outline and the corners to check for specks and notches.
6. Send it with 2 or 3 title options for the video (different from the thumbnail words).

## Video 1 example
Thumbnail: "STOP DELETING EMAILS!" + envelope with a red "9,700" badge + "DO THIS INSTEAD" (an
earlier version said "CLAUDE DOES IT FREE"). Video title options (the title carries the answer):
"Stop Deleting Emails by Hand: Use Claude Instead (Free)"; "How to Clean Your Gmail with Claude";
"Let Claude Clean Your Gmail Inbox for You (Free Plan)".

## Log (newest last)

Each time this skill is improved, add one dated line: what went wrong, and what changed.

- 2026-12-21: log started. Earlier changes are in the git history of this folder.
