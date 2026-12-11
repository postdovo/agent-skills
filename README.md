# Agent Skills by [PostDovo](https://postdovo.com)

Free, open-source skills that give AI assistants new abilities. They work in **Claude** and **ChatGPT**.

| Skill | What it does | Download |
|---|---|---|
| [App Ad Video Creator](app-ad-video-creator/) | Turns app screenshots and a logo into a 25-second animated video ad with voiceover and music | [Latest release](../../releases) |

More skills are coming. Click **Watch → Custom → Releases** at the top of this page to hear about new ones.

---

## App Ad Video Creator

Give your AI assistant a few app screenshots and your logo. Get back a vertical (1080×1920) video ad with a story, animated elements, a professional voiceover, background music and sound effects, ready for Instagram Reels, TikTok and YouTube Shorts.

### See what it makes

- **Claude, Zoolingo (real app):** https://youtube.com/shorts/mkmg1XZyKNM
- **ChatGPT, Zoolingo (found the screenshots online by itself):** https://youtube.com/shorts/Etepru8-I_o
- **ChatGPT, Daymark (an app ChatGPT invented by itself):** https://youtube.com/shorts/rW2rxjAY81M

Read the full story: [Free AI Skill That Turns App Screenshots Into Animated Video Ads](https://postdovo.com/free-ai-skill-animated-app-video-ads/)

### What it does

1. **Asks for the basics:** at least 3 screenshots and your logo or app icon. No generic templates.
2. **Learns your brand from your files:** measures your colors, matches your fonts and copies your text style, then saves a reusable **brand kit**.
3. **Writes a story:** the problem, your app as the answer, three quick wins, proof, and a call to action.
4. **Animates the details:** letters get traced, numbers count up, buttons get tapped, characters bounce.
5. **Adds sound:** a voiceover line for each scene, music that gets quieter under the voice, and sound effects on every animation.
6. **Checks before finishing:** preview frames first, then the full video.

### Install

Download `app-ad-video-creator-v1.0.zip` from [Releases](../../releases).

**Claude**
1. Make sure **Code execution and file creation** is on in Settings.
2. Go to **Customize → Skills**, click **+**, choose **Upload a skill** and select the zip.

**ChatGPT**
1. Click **Plugins** in the left sidebar and open the **Skills** tab.
2. Click **Add → Upload from your computer** and drop in the zip.
3. The skill appears under **Created by me**.

### Use it

Start a new chat, upload your screenshots and logo, and ask:

```text
Make a 25-second video ad for my app [app name].
It helps [audience] with [problem]. Proof: [downloads, rating].
Call to action: download free on [App Store / Google Play].
```

No screenshots handy? Some assistants (like ChatGPT with web search) can find your store page by themselves.

Next time, upload your **brand kit** zip together with your new screenshots to keep every ad on-brand.

### Good to know

- The first run downloads the voice model (about 350 MB, from GitHub) and your fonts (Google Fonts, from the npm registry), so it takes a little longer.
- Rendering a 25-second ad takes about 1–2 minutes.
- Characters from flat screenshots can move, bounce and turn, but they can't blink or talk unless you provide layered artwork.
- Results vary by assistant. Each one makes its own creative choices within the same rules.

### What's inside

```
app-ad-video-creator/
├── SKILL.md              instructions the AI follows
└── scripts/
    ├── adkit.py          cutouts, brand extraction, animation, phone mockup, rendering
    ├── template_ad.py    a complete story ad to fill in and customise
    ├── voiceover.py      voiceover with Kokoro (open-source text-to-speech)
    ├── music.py          background music and sound effects, timed to the animation
    └── mix.sh            final mix: voice, ducked music, social-media loudness
```

---

## Your ad is ready. Now post it everywhere.

Publish your video to Instagram, TikTok, YouTube, Facebook and more in one go with **[PostDovo's free social media scheduler](https://postdovo.com/tools/free-social-media-scheduler/)**. No sign-up needed to start.

Made by [PostDovo](https://postdovo.com).

## License

MIT. Free to use, change and share. See [LICENSE](LICENSE).
