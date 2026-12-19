# Tool Stack Reference

## Roles and common options

| Role | Common options | Notes |
|---|---|---|
| Niche & channel research | Nexlev, vidIQ, TubeBuddy, YouTube Studio | Nexlev has a Claude connector |
| Script & prompts | Claude | this skill |
| Image generation | Midjourney, Flux, Google Imagen, GPT Image, Leonardo, Ideogram | check character and style reference features |
| Video generation (image-to-video) | Google Veo, Kling, Runway, Sora, Hailuo/MiniMax, Seedance, Luma | check clip lengths, character-reference support, whether it generates speech natively, commercial terms |
| Character voices | ElevenLabs, Play.ht, Murf, Hume | one locked voice ID per character, emotion/style control matters |
| Music & SFX | Suno, Udio, ElevenLabs Music/SFX, Epidemic Sound, Artlist | use a plan with commercial rights |
| Lip-sync / talking characters | Kling lip-sync, HeyGen, Hedra, Runway, Sync Labs, Higgsfield | core tool for dialogue movies (pipeline A) |
| Editing | CapCut, DaVinci Resolve, Premiere Pro, Final Cut | |
| Captions / motion graphics | CapCut, Submagic, HyperFrames (HeyGen), After Effects | |
| Thumbnails & channel art | Canva, Photoshop, Nexlev thumbnail generator | Canva has a Claude connector |
| Storage | Google Drive, Dropbox, Notion | Drive has a Claude connector |
| Automation (optional) | n8n, Make, Zapier, or a custom script on the tools' APIs | |

Tool features and limits change often. If the user names a tool, ask them to confirm its current limits, or check its docs, before writing prompts to fit it.

## Dialogue pipelines

| | A: TTS + lip-sync | B: native-audio video | Hybrid |
|---|---|---|---|
| Flow | voice line → keyframe (with character ref) → lip-sync clip | one prompt → clip with speech | B for quick or background shots, A for leads and hero scenes |
| Face consistency | high (same keyframe refs) | medium | high where it matters |
| Voice consistency | high (same voice ID) | lower, can drift between clips | high for leads |
| Speed / cost | slower, more steps | fastest | middle |
| Best for | recurring cast, long series | one-offs, tests, Shorts | most channels |

Lip-sync works best with a front or 3/4 face, an unobstructed mouth, even light, one speaker per clip and clips of 8–10 s or less.

## Using connectors (when available in the session)

Search the available tools for these. Names may differ slightly.

**Nexlev (research and analytics)**
- Model channel: `channel_resolver` → `get_channel_analytics`, `get_geography_revenue`, `youtube_channel_outliers`, `get_bulk_video_transcripts`, `extract_video_frames_for_editing_animation_and_camera_style`, `youtube_video_comments` (for finding gaps)
- Niche research: `search_niche_finder_channels`, `faceless_outliers_videos`, `latest_discovered_faceless_niches`, `get_video_rpm`
- Ideas: `video_lab_idea_engine`, `search_viral_videos_small_channels`
- Thumbnails: `generate_thumbnail`, `edit_thumbnail`, `get_similar_thumbnails`
- Own channel review (STATE 13): `list_my_youtube_channels`, `get_my_video_analytics`, `get_my_audience_retention`, `get_my_traffic_sources`, `get_my_geography_report`, `get_my_revenue_report`

**Canva (design)**: `list-brand-kits`, `create-design`, `generate-image`, `export-design` for the logo, banner and thumbnails.

**Google Drive (storage)**: save `channel-profile.md` and project files so they carry across chats and devices. Use `search_files` to find an existing profile in STATE 0.

**HyperFrames by HeyGen**: effects and overlays on clips the user has already made. It does not generate footage.

## Batch automation (optional)

If the user has API access to their voice, image, lip-sync or video tools, offer a small script that reads `voice-lines/*.csv` and `shot-list.csv`, generates each voice line (`S01_L003_SARAH.mp3`), keyframe (`S01-004.png`) and clip (`S01-004_v1.mp4`), polls for results and saves them into the project folders. Keys go in environment variables, never in the script or the chat. A human still reviews the clips before editing.
