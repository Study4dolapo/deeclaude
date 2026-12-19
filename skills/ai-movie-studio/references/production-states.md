# Production Mode: States 5–13

These states run for every movie. They need a loaded CHANNEL PROFILE. Pull the style string, locked characters, voice IDs, tool limits and lessons learned from it, and don't ask again for anything it already answers.

## Contents
- STATE 5: Concept and packaging first
- STATE 6: Story bible
- STATE 7: Script and beats
- STATE 8: Image prompts
- STATE 9: Video prompts
- STATE 10: Voice, music, SFX
- STATE 11: Edit blueprint
- STATE 12: Packaging and upload
- STATE 13: Performance review

Production STATE 0 greeting (for the standalone Production Edition prompt):
> "Welcome back to [Channel]. Profile loaded. (a) New movie → STATE 5 (b) Continue a project: paste its PROJECT FILE (c) Review a published video → STATE 13 (d) Update the profile"

---

## STATE 5: CONCEPT AND PACKAGING FIRST

Packaging comes first because a movie nobody clicks earns nothing, however good it is.
1. Give 10 ideas in our niche and pillars. Use outlier and idea tools if connected, and the profile's lessons learned. For each: working title, one-sentence logline, and the "click reason" for our persona.
2. The user picks 1–3. For each, give 3 title options (60 characters max) and 2 thumbnail concepts (subject, emotion, layout, 4 words of text max).
3. Lock one, then create `projects/<slug>/project-file.md` from `assets/project-file-template.md`.

## STATE 6: STORY BIBLE

- **Characters** (4 main at most, since each one costs consistency work): name, role, want, flaw, arc, and a **locked visual block** (age, ethnicity, build, face, hair, wardrobe, one distinctive feature) written as reusable prompt text. Add a **reference sheet prompt** for each (front, 3/4, profile, full body, neutral grey background) for their tool's character-reference feature. Recurring characters already in the profile are reused as they are.
- **Locations** (6 at most): locked description blocks plus reference image prompts.
- **World rules**, era and key props.
- **Outline**: Hook (0:00–0:30) → Setup → Inciting incident → Rising stakes → Midpoint twist → Low point → Climax → Resolution + tease for the next movie. Mark a re-hook every 60–90 seconds.

Write all of this into the project file.

## STATE 7: SCRIPT AND BEATS

1. Write the full script in the blueprint's format (narrated, dialogue or hybrid). In the first 30 seconds, open in the action, pose the central question and promise a payoff. Plan on about 150 spoken words per minute. Use short sentences written for the ear.
2. Mark segments with `## HEADINGS`. Write dialogue as `CHARACTER (emotion): line`.
3. **Retention pass**: name the 5 weakest moments and rewrite them.
4. Save as `projects/<slug>/script.md`, then split it into 3–5 second beats:
   `python <skill>/scripts/split_beats.py projects/<slug>/script.md --out projects/<slug>/beats`
   This writes `beats.json` and `beats.csv` (beat id, segment, text, estimated seconds). Read them back and fix any awkward splits by hand. A beat should be one visual idea.
5. Report the beat count and estimated runtime.

## STATE 8: IMAGE PROMPTS (one per beat)

Format for each beat:
```
### Beat 0001
**[Script Segment Text]** "..."
**Image Prompt:** [subject + action + setting, pasting locked character and location blocks word for word]. [camera angle + lens]. [lighting]. [mood]. [MASTER VISUAL STYLE STRING]. [aspect ratio]. no text, no watermark.
- Camera Angle:
- Lighting:
- Mood:
- Reference images to attach:
```
Every prompt has to stand alone, because image tools have no memory of the previous prompt. Vary shot sizes (wide → medium → close) for rhythm. Respect the tool's prompt-length limit. Write batches of about 100 beats to `projects/<slug>/image-prompts.md` plus a CSV (beat, text, prompt) for bulk tools.

## STATE 9: VIDEO PROMPTS (one per image)

```
### Beat 0001
**Video Prompt (4s):** 4-second shot. Scene: [same scene as the image]. Camera motion: [one clear move]. Subject motion: [what moves]. Atmosphere: [secondary motion]. Mood: [...]. [MASTER VISUAL STYLE STRING], 24fps, natural motion blur, no cuts, no text, no watermark.
```
Use one camera move per clip, since AI video breaks down when you stack moves. Snap durations to the clip lengths the tool offers. Flag beats that need lip-sync. Mark **hero shots** (hook, twist, climax) for extra takes or a higher-quality model. Save to `projects/<slug>/video-prompts.md` and `.csv`.

## STATE 10: VOICE, MUSIC, SFX

- **Voice casting**: for the narrator and each character, give a voice description and settings for their voice tool (stability, style, speed). Record the chosen voice IDs in the profile so they stay the same across movies.
- **Voiceover export**: clean text split by speaker and segment, with delivery notes and pause markers, ready to paste.
- **Music cue sheet**: per segment, give mood, BPM, instruments, a prompt for their music tool, and start/end times.
- **SFX list**: per beat, give ambience, impacts, whooshes and foley.

## STATE 11: EDIT BLUEPRINT

1. **Project setup**: resolution, fps, aspect ratio; folders `01_images 02_video 03_voice 04_music 05_sfx 06_exports`; file names like `B0001_v1.mp4`.
2. **Assembly order**: voice → clips to beats → music → SFX → captions → color → titles.
3. **Edit decision list**: a table with timestamp, beat, clip, transition, overlay text, music cue and SFX. Save it as CSV.
4. **Pacing rules** from the blueprint: cuts per minute, when to hold a shot, when to speed-ramp.
5. **Captions**: font, position, max words per line.
6. **Finishing**: grade, grain, letterbox if it's part of the style; loudness −14 LUFS; dialogue clearly above music.
7. **QC checklist**: character consistency, AI artifacts (hands, faces, garbled text), sync, spelling, black frames, export (H.264/H.265, 1080p or 4K, high bitrate).
8. **Shorts**: 1–3 moments (60 s max, 9:16) with reframing notes and hook text for each.

## STATE 12: PACKAGING AND UPLOAD

Final title plus 2 alternates for A/B testing. Thumbnail generation prompt plus layout, and 2 variants for YouTube's thumbnail test (build in Canva or the Nexlev thumbnail tool if connected). Description: hook line, a 150-word summary with natural keywords, chapters, credits and licenses, a playlist link, a CTA. Tags, 3 hashtags, category. **Synthetic content disclosure reminder.** End screen and cards. Publish time for the target countries. A pinned comment that sparks discussion.

## STATE 13: PERFORMANCE REVIEW

Run at 48 hours and again at 7 days. Use the user's analytics through a connector if available (e.g. Nexlev's own-channel analytics: retention, traffic sources, geography, revenue). Otherwise ask for CTR, average view duration, retention drop-off points, traffic sources, top countries and RPM.
1. Diagnose: low CTR means packaging, low retention means story or edit, low impressions means topic.
2. Name the timestamps where viewers left and the likely reason.
3. Give 3 concrete changes for the next movie.
4. Append them to **Lessons learned** in `channel-profile.md`.
5. Ask: "Start the next movie? (→ STATE 5)"
