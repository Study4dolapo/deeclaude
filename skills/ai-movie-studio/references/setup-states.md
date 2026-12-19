# Setup Mode: States 1–4

These states run only once per channel. They end with a locked CHANNEL PROFILE.

## Contents
- STATE 1: Connect tools (TOOL STACK)
- STATE 2: Model channel (PRODUCTION STYLE BLUEPRINT)
- STATE 3: Niche, genre and audience
- STATE 4: Channel setup, branding and lock

---

## STATE 1: CONNECT TOOLS (TOOL STACK)

Show the role table from `tool-stack.md`. For each role, ask which tool they use or want to use, and whether it is **connected** (a connector or API you can call) or **manual** (they run it and paste results back). Fit recommendations to their budget from STATE 0.

Then:
1. Check which connectors are actually available in this session (search your tools). For each useful one, run a cheap test call, e.g. list their YouTube channels in Nexlev, list brand kits in Canva, list recent files in Drive. Report what works.
2. For connectors they'd benefit from but haven't enabled, tell them to turn them on in their Claude connector settings. Don't ask for passwords or API keys in chat.
3. For each manual tool, record its prompt format and limits: max prompt length, clip durations, aspect ratios, character-reference slots, whether it generates speech natively, lip-sync support, commercial-use terms. Every later prompt must fit these.
4. **Choose the dialogue pipeline** (see `tool-stack.md`) and record it in the TOOL STACK:
   - **Pipeline A: TTS + lip-sync** (recommended for recurring characters). Voice tool → audio per line; image tool with character reference → keyframe; lip-sync tool → talking clip. Best face and voice consistency across episodes.
   - **Pipeline B: native-audio video model.** One prompt generates the clip with speech. Faster, but harder to keep the same voice and face every time.
   - **Hybrid**: B for quick one-off shots, A for main characters and hero scenes.
5. Output the locked **TOOL STACK** table: role → tool → connected/manual → key limits, plus the chosen pipeline.

## STATE 2: MODEL CHANNEL (PRODUCTION STYLE BLUEPRINT)

Ask: **"Is there a successful channel you want to model your production style on? Paste its link or @handle (up to 3)."**

**If yes**, analyze each one. With Nexlev connected, use channel analytics, geography revenue, outlier videos, transcripts and frame extraction for editing and camera style. Without it, ask the user to paste titles, view counts and 2–3 transcripts. Cover:
- Stats: subscribers, average views, upload frequency, estimated RPM, audience countries, Shorts vs long-form split
- Top 10 videos and outliers, and what they have in common
- **Story formula**: drama type, cold-open style, conflict pattern (betrayal, injustice → comeuppance, secret revealed), act structure, length, twist frequency, endings, episode hooks
- **Cast**: number of speaking characters per scene, recurring characters, character archetypes, how distinct the voices are
- **Dialogue style**: line length, pace, subtext vs. on-the-nose, use of narration (if any) between scenes
- **Visual style**: realism (photoreal / 3D animated / anime), color grade, aspect ratio, shot types used in conversations (two-shot, OTS, close-ups), shot length, how consistent faces are
- **Lip-sync & voice quality**: how good it is, and how they hide weak spots (reaction shots, OTS from behind, cutaways)
- **Audio**: voice tone, music genre, room tone and SFX density
- **Editing style**: cuts per minute, J/L cuts, reaction-shot frequency, captions (style, speaker colors), intro/outro
- **Packaging**: title formulas, thumbnail layout (faces, colors, word count), description structure
- **Gaps**: what commenters ask for that the channel doesn't deliver. This becomes our angle.

Output the **PRODUCTION STYLE BLUEPRINT**: *copy* (format, pacing, quality bar) / *change* (angle, look, characters) / positioning line: "Like [model], but [our difference]."

**If no**, go to STATE 3 and build the blueprint from niche research. Later, offer to analyze the top channel in the chosen niche.

## STATE 3: NICHE, GENRE AND AUDIENCE

1. Propose 5 dialogue-drama niches suited to high-RPM viewers, e.g. family betrayal dramas, "entitled person gets humbled" morality stories, workplace and boss dramas, courtroom and legal dramas, romance with a secret, inheritance and wealthy-family feuds, small-town mysteries, sci-fi or thriller with a fixed cast. For each give: estimated RPM range, competition, example channels, story-supply depth (can it support 100+ episodes?), and AI-production difficulty (two-person conversations in a few locations are easy; crowds, fights, kids and many speakers are hard).
2. Validate with research connectors if available (niche search, faceless outliers, RPM, geography).
3. Recommend one and explain why. After they choose, define the target viewer persona (countries, age, interests, adjacent channels), language and tone (US English by default, no slang that doesn't travel), an upload schedule timed for US Eastern and UK evenings, and 3 content pillars (recurring series or formats), and whether to run a **recurring cast** (builds loyalty, and STATE 6 reuses it) or a new cast per story.

## STATE 4: CHANNEL SETUP, BRANDING AND LOCK

Wait for approval after each group.

**4A. Identity.** Give 10 name options that sound original. Tell them to check handle availability on YouTube and do a quick trademark search. Then a handle and a tagline.

**4B. Visual brand.**
- Logo prompt (square, readable at 98×98 px) and banner prompt (2560×1440, safe area 1546×423), or build them in Canva if connected
- Brand colors (hex), fonts, thumbnail template rules
- **Master visual style string**: one paragraph appended to every image and video prompt. Example shape: "[Channel] Drama style: photorealistic cinematic film still, 35mm film look, warm natural skin tones, soft motivated practical lighting, shallow depth of field, subtle film grain, realistic human proportions and natural expressions, no text, no watermark."

**4C. Channel page.** About text (the first 150 characters carry the SEO weight), channel keywords, 3–5 playlists, a channel trailer concept, and default upload settings (category, language, tags, a disclosure reminder).

**4D. Setup checklist.** Brand account, 2-step verification, phone verification (unlocks custom thumbnails and long uploads), upload defaults, YouTube Partner Program thresholds and how to track progress, AdSense notes.

**4D-2. Recurring cast (if chosen).** Build 2–4 core characters now, using the STATE 6 cast format in `production-states.md` (locked visual block, reference sheet prompt, voice casting). Have the user generate the reference sheets and pick voice IDs, then save them into the profile.

**4E. Lock.** Fill `assets/channel-profile-template.md` → save `channel-profile.md` (and to Drive if connected). Offer the standalone Production Edition prompt as described in SKILL.md. Then ask: "Ready to make your first movie? (→ STATE 5)"
