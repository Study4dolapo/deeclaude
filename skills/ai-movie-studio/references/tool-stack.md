# Tool Stack Reference

## Roles and common options

| Role | Common options | Notes |
|---|---|---|
| Niche & channel research | Nexlev, vidIQ, TubeBuddy, YouTube Studio | Nexlev has a Claude connector |
| Script & prompts | Claude | this skill |
| Image generation | Midjourney, Flux, Google Imagen, GPT Image, Leonardo, Ideogram | check character and style reference features |
| Video generation (image-to-video) | Google Veo, Kling, Runway, Sora, Hailuo/MiniMax, Seedance, Luma | check clip lengths, start/end-frame support, commercial terms |
| Voice / narration / dialogue | ElevenLabs, Play.ht, Murf | record voice IDs in the profile |
| Music & SFX | Suno, Udio, ElevenLabs Music/SFX, Epidemic Sound, Artlist | use a plan with commercial rights |
| Lip-sync | Kling lip-sync, HeyGen, Hedra, Runway | only if characters speak on screen |
| Editing | CapCut, DaVinci Resolve, Premiere Pro, Final Cut | |
| Captions / motion graphics | CapCut, Submagic, HyperFrames (HeyGen), After Effects | |
| Thumbnails & channel art | Canva, Photoshop, Nexlev thumbnail generator | Canva has a Claude connector |
| Storage | Google Drive, Dropbox, Notion | Drive has a Claude connector |
| Automation (optional) | n8n, Make, Zapier, or a custom script on the tools' APIs | |

Tool features and limits change often. If the user names a tool, ask them to confirm its current limits, or check its docs, before writing prompts to fit it.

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

If the user has API access to their image, video or voice tools, offer a small script that reads `image-prompts.csv` / `video-prompts.csv`, submits each beat, polls for results, and saves files as `B0001_v1.png` / `B0001_v1.mp4` in the project folders. Keys go in environment variables, never in the script or the chat. A human still reviews the clips before editing.
