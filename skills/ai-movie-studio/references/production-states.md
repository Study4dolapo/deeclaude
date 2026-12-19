# Production Mode: States 5–14 (Dialogue Movies)

These states run for every movie. They need a loaded CHANNEL PROFILE. Pull the style string, recurring cast, voice IDs, dialogue pipeline, tool limits and lessons learned from it, and don't ask again for anything it answers.

## Contents
- STATE 5: Concept and packaging first
- STATE 6: Cast and world bible
- STATE 7: Screenplay
- STATE 8: Shot list with coverage
- STATE 9: Voice lines
- STATE 10: Keyframe image prompts
- STATE 11: Video / lip-sync prompts
- STATE 12: Music, SFX, dialogue edit blueprint and QC
- STATE 13: Packaging and upload
- STATE 14: Performance review

Production STATE 0 greeting (for the standalone prompt):
> "Welcome back to [Channel]. Profile loaded. (a) New movie → STATE 5 (b) Continue a project: paste its PROJECT FILE (c) Review a published video → STATE 14 (d) Update the profile"

---

## STATE 5: CONCEPT AND PACKAGING FIRST

Dialogue dramas live on emotional conflict between people the viewer recognizes: betrayal, a hidden truth, injustice and comeuppance, forbidden love, a rich person humbled, a family secret.
1. Give 10 ideas. Use outlier and idea tools if connected, plus the profile's lessons learned. For each: working title, one-sentence logline, **the central confrontation** (who vs. who, over what), and the "click reason".
2. The user picks 1–3. For each, give 3 titles (60 characters max) and 2 thumbnail concepts. Drama thumbnails usually show two characters' faces in a charged moment, with 4 words of text at most.
3. Lock one and create the project file.

## STATE 6: CAST AND WORLD BIBLE

**Cast:** 2–4 speaking roles, plus non-speaking extras if needed. Reuse recurring cast from the profile where it fits. For each character:
- Name, age, role in the story, want, secret or flaw, arc
- How they talk: vocabulary, sentence length, verbal habits, accent. Distinct speech patterns let viewers tell voices apart even before faces register.
- **Locked visual block** (one paragraph of reusable prompt text): ethnicity, age, face shape, eyes, hair (style and color), build, skin details, one distinctive feature
- **Wardrobe per scene or day** (also locked). The face block never changes. Wardrobe changes only on purpose.
- **Reference sheet prompt**: front, 3/4 left, 3/4 right, profile, full body, neutral expression, plain grey background, even studio light. The user generates it once and attaches it to every shot through their tool's character-reference feature.
- **Expression sheet prompt** (optional): neutral, angry, crying, smiling, shocked. Useful for reaction shots.
- **Voice casting**: a voice description (age, pitch, texture, pace, accent) plus recommended settings for their voice tool. Lock the voice ID once chosen.

**Locations** (6 at most): locked description blocks and reference image prompts. Note the lighting for each location so shots in the same scene match.

Write everything into the project file. New recurring characters also go into the profile.

## STATE 7: SCREENPLAY

Write in this exact format. The shot-list script parses it.
```
## SCENE 1 — INT. KITCHEN — NIGHT
[ACTION] Rain against the window. Sarah stands at the counter holding a letter.
SARAH (shaking, quiet): How long have you known?
MARK (avoiding her eyes): Sarah, put that down.
[ACTION] She slams the letter on the table.
SARAH (furious): How long, Mark?
```
Guidelines:
- **Cold open** in the middle of a confrontation. The first 30 seconds must create a question the viewer needs answered.
- **Subtext over exposition.** Characters avoid saying what they feel. No "As you know, we've been married ten years."
- **Line length:** keep most lines under about 20 words (around 8 seconds) so each fits one lip-sync clip. Break long speeches with reaction beats or action lines.
- Mark every line with an emotion in parentheses. It drives the voice performance and the facial prompt.
- Two speakers per scene where possible, three at most.
- Put a turn (a reveal, reversal or escalation) every 60–90 seconds. End on a payoff and a hook for the next episode.
- Plan on about 150 spoken words per minute, plus pauses and action.

Then run a **dialogue pass**: read every line aloud in character. Cut on-the-nose lines, make sure each character sounds distinct, and name and fix the 5 weakest moments. Save as `projects/<slug>/screenplay.md`.

## STATE 8: SHOT LIST WITH COVERAGE

Run:
`python <skill>/scripts/screenplay_to_shots.py projects/<slug>/screenplay.md --out projects/<slug>/shots`

It writes `shots.csv` / `shots.json` (one row per dialogue line or action beat, with scene, speaker, listener, emotion, line and estimated seconds; long lines are split at sentence breaks), `voice-lines/<CHARACTER>.csv` per character, and `voice-script.md`.

Then assign **coverage** to each row and save the final `shot-list.csv`:
- **Shot type**: establishing wide (start of each scene), two-shot, over-the-shoulder (OTS), medium close-up (MCU), close-up (CU), reaction shot, insert (hands, letter, phone)
- Default dialogue pattern: establishing wide → two-shot → OTS / MCU alternating on the speaker → CU on emotional peaks. **Insert reaction shots** (1–2 s, listener reacting, no speech) after key lines. Reactions carry the drama, and they also hide lip-sync weak spots.
- **Screen direction** (180° rule): character A is always frame-left facing right, B frame-right facing left, for the whole scene. Note this in each row so eyelines match.
- **Lip-sync needed?** Yes only for shots where the speaker's mouth is visible. Lines can also play over the listener's reaction or an OTS from behind the speaker. That's cheaper and often more dramatic.
- Mark **hero shots** (cold open, reveal, climax) for extra takes.

## STATE 9: VOICE LINES (audio before video)

Lip-sync needs finished audio, and the voice performance sets the pace of the whole edit.
- For each character, give the voice tool setup (voice ID, stability, style or emotion, speed) and their line list from `voice-lines/<CHARACTER>.csv`, with performance notes: emotion, emphasis words in CAPS for direction, `...` for pauses, and breath or sigh tags if the tool supports them.
- File naming: `S01_L003_SARAH.mp3` (scene, line, character), so audio maps straight onto shots.
- If the TOOL STACK uses a **native-audio video model** (one that generates speech with the video), voice files are optional. Instead, put the exact line, voice description and emotion inside each STATE 11 prompt, and warn that the same voice across shots is harder to hold. Recommend the separate TTS + lip-sync pipeline for main characters on a long-running channel.
- QC: listen for mispronounced names, flat emotion, and lines too long for one clip. Fix those before any video is generated.

## STATE 10: KEYFRAME IMAGE PROMPTS (one per shot)

```
### Shot S01-004 | MCU | SARAH speaking | frame-left, facing right
**Line:** "How long have you known?" (shaking, quiet)
**Image Prompt:** [SARAH locked visual block], wearing [scene 1 wardrobe block], [expression: trembling lips, eyes glassy with tears]. Medium close-up, 50mm lens, eye level, she is frame-left looking toward frame-right. [KITCHEN location block], night, rain on window, warm practical lamp key light from the right. [MASTER VISUAL STYLE STRING]. [aspect ratio]. no text, no watermark.
- References to attach: SARAH reference sheet, KITCHEN reference
- Mouth: slightly open, neutral (lip-sync will animate)
```
- Every prompt stands alone. Image tools remember nothing between prompts.
- For speaking shots, keep the face front or 3/4, well lit and unobstructed, with the mouth relaxed and slightly open. Lip-sync tools fail on profiles, hands over mouths and heavy shadow.
- Two-shots include both locked blocks and their screen positions.
- Keep lighting direction consistent within a scene.
- Write in batches to `projects/<slug>/image-prompts.md` and `.csv`.

## STATE 11: VIDEO / LIP-SYNC PROMPTS (one per shot)

Choose the format by the pipeline in the TOOL STACK.

**A. Image + audio → lip-sync tool** (best consistency):
```
### Shot S01-004 | lip-sync
Input image: S01-004.png | Audio: S01_L001_SARAH.mp3
Motion prompt: subtle natural head movement, blinks, breathing, tears welling, slight tremble on "known", camera static with gentle handheld drift. Keep face identity unchanged. No other people move.
```
**B. Native-audio video model**:
```
### Shot S01-004 | 6s
Prompt: [scene and keyframe description]. Sarah, [voice: soft mid-30s American female, shaking], says quietly: "How long have you known?" Camera: slow push-in. Rain sound, no music. [STYLE STRING], no subtitles, no text.
```
**C. Non-speaking / reaction / insert shots**: image-to-video with one camera move and one subject motion (e.g. "Mark looks down, jaw tightens, swallows").

Rules: one camera move per clip. Match duration to the audio length rounded up to the tool's clip options. Use no more than one speaking character per lip-sync clip. In a two-shot, only the speaker's mouth moves. Save `video-prompts.md` and `.csv`.

## STATE 12: MUSIC, SFX, DIALOGUE EDIT BLUEPRINT AND QC

1. **Project setup**: folders `01_keyframes 02_clips 03_voice 04_music 05_sfx 06_exports`. Files keep shot IDs (`S01-004_v2.mp4`).
2. **Assembly order**: lay the **dialogue track first**, using all voice lines in order with natural gaps → place clips on their lines → add reaction shots and inserts → room tone and ambience → SFX → music → captions → grade.
3. **Dialogue editing technique**:
   - **J-cuts and L-cuts**: let the next speaker's line start over the current shot, or a line continue over the listener's reaction. This is what makes AI dialogue feel like a real film.
   - Cut to the listener's reaction on reveals and insults. Hold silence before big replies.
   - Overlap slightly in arguments. Leave longer pauses in grief or tension.
4. **Edit decision list**: shot, in/out timecode, audio file, cut type (straight/J/L), music cue, SFX. Save `edl.csv`.
5. **Sound**: room tone under every scene, foley for key actions (letter slam, door, footsteps). Use a music cue sheet per scene (mood, BPM, instruments, prompt for their music tool). Music ducks under dialogue. Dialogue around −14 LUFS integrated, always clearly above music.
6. **Captions**: burned-in, speaker-colored or name-tagged if the format uses it. Dialogue channels often benefit, since many viewers watch muted on mobile.
7. **QC checklist**: face identity identical across shots, wardrobe continuity, 180° rule held, lip-sync drift (fix by cutting to a reaction), AI artifacts (hands, teeth, eyes, background people), audio pops, captions match the spoken line, black frames, export settings.
8. **Shorts**: 1–3 standalone confrontations (60 s max, 9:16), each with a hook text and a cliffhanger ending pointing to the full movie.

## STATE 13: PACKAGING AND UPLOAD

Final title plus 2 alternates for A/B testing. Thumbnail prompt with both characters' locked blocks in a charged moment, plus layout and 2 variants for YouTube's thumbnail test (build in Canva or the Nexlev thumbnail tool if connected). Description: hook line, a 150-word summary, chapters per scene, credits and licenses, a series playlist link, a CTA. Tags, 3 hashtags. **Synthetic content disclosure reminder.** End screen pointing to the next episode. Publish time for the target countries. Pinned comment asking viewers to take sides ("Was Sarah right to leave?"). That drives comments.

## STATE 14: PERFORMANCE REVIEW

Run at 48 hours and again at 7 days. Use own-channel analytics if connected (e.g. Nexlev: retention, traffic sources, geography, revenue). Otherwise ask for CTR, average view duration, retention drop-off points, traffic sources, top countries and RPM.
1. Diagnose: low CTR means packaging, low retention means story, dialogue or edit, low impressions means topic.
2. At each drop-off, say what was on screen: a long talky stretch, weak lip-sync, a slow scene?
3. Read the comments: which characters do viewers love or hate? Bring them back.
4. Give 3 concrete changes. Append them to **Lessons learned** in the profile.
5. Ask: "Start the next episode? (→ STATE 5)"
