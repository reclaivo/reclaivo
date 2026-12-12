# Video template v1 (APPROVED by Abyan, 12 Dec 2026)

Base template for the occasional 4th pipeline post (a short explainer video). NOT in use yet. Do not add it to the 13:00 pipeline or any scheduled task until Abyan says so. The approved example is example_v11.mp4 (42.6s, 1280x720, 30fps).

## Files
- template.html : the whole scene, driven by render(t). Edit the text, timings and cards here.
- render.py : `python3 render.py A B` films frames A to B-1 into a frames folder (Playwright Chromium, 1280x720, 30fps, JPEG q92). Run two halves in parallel (0 639 and 639 1278).
- shot.py : `python3 shot.py t1 t2 ...` writes still frames for checking.
- chk.py : scans the whole video for any element too close to the edges (64px margin). Must print nothing, apart from a brief slide-in.
- audio.py : builds the music and sound effects mix (numpy, original track, about 127 BPM, ducked under the voice).
- assets/ : topo line layers (topoW1, topoW2, topoV), profile photo me.png, the voiceover used, the example mix.
- Scripts were written to run from /tmp/vid. Copy this folder there (or change the paths at the top of each script) before running.
- Encode: `ffmpeg -framerate 30 -i frames/f_%05d.jpg -i mix.wav -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest out.mp4`. The video length is the voice length plus a hold on the end card.

## Abyan's rules (every one is mandatory)
1. Purpose: educational explainer, not a promo. The voiceover never says his name. His name appears on screen only.
2. His name is always shown with the blue verified check AND both usernames with logos: LinkedIn "abyanhammad", X and Threads "abyanhammad_". Use the NAMEH helper everywhere. Name, photo and usernames only. No taglines, no "AI automation" wording about who he is.
3. His profile photo is used at original crop (cover), never zoomed, and not as a redundant element.
4. (Updated 12 Dec 2026, clarified) At least 90 percent of the cards in the video must be REAL Abyan tweets, exactly like his carousel tweets: white tweet card with photo, name, blue check, both usernames with logos, the tweet text, and the reply/retweet/like/share row. Use the TW() helper for them. Only a few other cards (calendar, checklist, tool chips, icons) are allowed. Original rule: Twitter (tweet) style cards are the main style: one at the START, at least one in the MIDDLE, and one at the END. Any card holding his name is a white tweet card (Liberation Sans, bold name, grey handles), matching the carousels.
5. The end is the tweet card that morphs into the name card, with his email on it (connect@abyanhammad.com). No separate end card, no dark scene.
6. Keep everything away from the edges. Nothing may sit close to or move off screen, at any time (64px margin, check with chk.py). Slide-ins travel short distances.
7. Text on cards must move with the card. No blur filters or backdrop blur on cards while they animate (this caused the glitch).
8. Centre letters and initials exactly in their boxes (tile crops must be compensated).
9. Backgrounds: animated flowing colour blobs, slightly dark, with the carousel topo lines on top at LOW opacity (about 0.3). First 2.5s uses the pale version. Never the dark orbit scene, the streak bands, or a separate end card.
10. Dim the background behind the big statement text ("Nobody can see what is stuck.") so it is readable; old cards fade out behind it.
11. Things happen quickly but every text stays on screen long enough to read. Typed text is synced to the voice.
12. Glass look: liquid glass touch, soft rim and sheen, pop-in with a back ease, gentle floating, slow zoom.
13. Avoid the AI-slop look: no cartoon faces. People are lettered circles, the agent is a plain sparkle icon.
14. Numbers, times and prices on screen are written as digits.
15. Sound: background music and sound effects (whooshes at scene changes, pops, clicks, typing ticks, a final chime), ducked under the voice, like the reference video.
16. The caption, when posted, must say he created a short explainer with the things it covers.
17. Cadence plan: after every 6 carousels, 1 video (changed from 3 on 12 Dec 2026). Not started yet; wait for Abyan to say so.
18. (12 Dec 2026) Colours: use only his 3 brand colours in cards and text (violet #6D28D9, near black, white, with grey for secondary text). No red, green, orange or other colours in text boxes. Backgrounds may keep the blue, violet and pink blobs. The blue verified check and the LinkedIn and X logos keep their own colours.
19. Liquid glass: tweet cards keep the carousel liquid glass look (translucent white, rim highlights, sheen, soft shadow). Card content must sit above the sheen so text stays crisp.
20. Some tweets are from AI agents (name plus violet 'AI agent' tag, robot profile picture, handle). Abyan tweets carry his photo, check and both usernames. Use TWA() for agent tweets and TW() for his.
21. Give every card clear padding from its neighbours (no cards touching, no circle icons crowding tweets, at least about 30px gaps).
