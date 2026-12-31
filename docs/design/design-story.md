# How the Weave site was designed

How the Weave website came together and why it looks the way it does. Pieced together from `HANDOVER.md`, the CSS in `index.html`, `placeholder-audit.md` and the git history (2026-11-12 to 2026-12-10, 15 commits).

## 1. It started from a written brief

The design came from a handover note written on 2026-11-13 in the Weave app session, not from a blank page. The note fixed the main decisions before any layout work began.

**The ask:** redesign the landing page. The old page was a dark screen with a centred yellow icon, "Weave", one line of text and two links. The new one had to look designed, not generated. "AI slop" was the word for what to avoid.

**House rules:**

- The logo stays as it is: a yellow rounded square whose top-right corner lifts as a black quarter circle (`icon.svg`).
- `/privacy/` is the URL every app store points at, so that path never moves and its claims must stay true to the app.
- Plain words, no jargon, short.
- The user commits and deploys, not the assistant.

## 2. The brand

| Thing                | Value                                                                                           |
| -------------------- | ----------------------------------------------------------------------------------------------- |
| Yellow               | `#F5C84C` (the icon)                                                                            |
| Ink                  | `#141414` (the icon's corner)                                                                   |
| Section colours      | green `#CFE8D6`, blue `#D4E2FA`, purple `#E0D8FA`, pink `#F6D5E3` (the app's list colours)      |
| Font                 | Geist: Medium (500) for headlines, Regular (400) for text. Served from `fonts/`, with `OFL.txt` |
| Lines already in use | "Remember less. Do more.", "Your whole day, on one thread.", "Your to-dos, finally sorted."     |
| Tone                 | Friendly, a bit playful ("hi, laundry"), short sentences, no hype                               |

## 3. It copied the style of the App Store images

The store preview images, drawn by scripts in the app repo, were already liked. So the site reused what made them work:

1. **Real app screens.** Every picture is the actual app with believable sample tasks ("Send the Q4 report to Anna 11:00", "Post the parcel 17:30"). No invented UI. These are the files in `img/`.
2. **One short headline, one word marked.** For example "Lists that feel like _paper_." The marked word sits on a rounded highlighter block.
3. **One colour per section,** rotating yellow, green, purple, ink and blue, so the page reads as one set.
4. **Lifted callouts.** A crop of the UI, enlarged, rotated 1.5–3° and lifted, so the eye goes to one feature.
5. **Depth from overlap.** A phone in front of a laptop, or two phones tilted against each other.

**What was rejected, and what that taught:**

- A blurred navy-to-brown gradient behind the Microsoft Store poster ("looks AI slop").
- A yellow icon on a yellow background (it disappears).

**What was liked instead:** the Microsoft Store poster. Flat yellow, the black corner made huge in the top right, "Weave" in big ink type, and "Remember less. Do more." under it.

**The lesson for the web:** flat fields of brand colour, big Geist type and real screens. No blurred gradients, glows or glass.

## 4. The design direction

The direction was picked with the `design-taste-frontend` skill: **"The sentence is the layout."**

**The idea:** the headline is the store line "Remember less. / Do [ ] more." The gap in the sentence holds a small white card showing the app's real Today strip (`img/today-strip.webp`), and the card's top-right corner is Weave's lifted corner. So the sentence holds the product, drawn as the logo.

**The one interactive part:** "Type it the way you'd say it." You type a task with a time ("Dentist fri 10am", "Call mum tomorrow 6pm") and it lands in a small list with the time read out ("Fri 10:00", "Tomorrow 18:00"). Rows can be ticked off, and the list is saved in the browser. It only claims what the app really does: day and time words, no "every Tuesday" parsing.

### Sections, in order

1. **Hero, two fields.** An ink field with line 1 in yellow, then a yellow field with line 2 in ink and the card in the gap.
2. **Try it.** The live input, the list at real app size, three example buttons.
3. **What Weave does: sentences with switches.** Full-width bands, each with one sentence and a working toggle. When a toggle is on, its band fills with a list colour and a consequence line appears:
   - "Ring me right on the minute." (yellow)
   - "Keep working with no signal." (green)
   - "Sync my phone, Mac and PC." (blue)
   - "Float a list above every app." (purple)
   - "Repeat it, then forget it." (pink)
4. **On every screen.** A row of real screens on ink, one frame lifted: phone, Mac, mini bar, dark mode, Windows search.
5. **Yours, and only yours.** A privacy paragraph with the Weave mark as a drop cap, plus three facts: Free, No account needed, Delete anytime.
6. **Get it: "Phone or / computer?"** A full-screen ink field with two buttons.
7. **Footer.** A yellow field, "Remember less, starting today.", links, and a huge "Weave" cut off by the bottom edge.

### Motion

- The top bar's colour follows the section under it (300 ms).
- Each section's parts rise in, staggered about 80 ms apart.
- The hero card's corner lifts in on load, and the Today strip drifts slowly.
- Buttons and toggles respond to hover and press.
- All motion turns off under reduced-motion settings.

### Rules kept from the skill

- Headlines are at most two lines at every width.
- Margins are equal on both sides.
- No small labels above headings, no 01/02/03 numbering.
- No hairline dividers, gradients, shadows at rest, glass or emoji.
- Checked with the skill's `lint.mjs` and `inspect.mjs` at 1440, 768 and 390 px, looking at every screenshot.

## 5. The CSS keeps it consistent

Every page is built from a small set of shared variables:

| Token                                     | Purpose                                            |
| ----------------------------------------- | -------------------------------------------------- |
| `--yellow`, `--ink`, `--paper`, `--white` | Base colours                                       |
| `--green`, `--blue`, `--purple`, `--pink` | Section colours                                    |
| `--soft`, `--soft-on-ink`                 | Softer text on light and dark backgrounds          |
| `--m: clamp(16px, 3vw, 44px)`             | Side margin that scales with screen width          |
| `--gap: clamp(120px, 14vw, 200px)`        | Space between sections                             |
| `--out: cubic-bezier(.16, 1, .3, 1)`      | The single easing curve for all motion             |
| `--radius-ui: 14px`                       | The single corner radius                           |
| `--bar`                                   | Top bar height (58 px on phones, 64 px on desktop) |

Few tokens and one of each kind (one easing, one radius, one font) is why every page feels like the same product.

## 6. The copy stayed true

The page may only say what the app does:

- offline-first, saving on the device before anything else;
- reminders that ring on the minute;
- optional email sign-in to sync phone, Mac and PC;
- a mini bar on Mac and Windows only;
- no ads, analytics or tracking.

`placeholder-audit.md` tracked every placeholder until it was confirmed. As the apps moved forward, the links were updated each time:

- **At first:** email for a beta invite.
- **Then:** TestFlight links.
- **Now:** the App Store (iPhone and Mac).

## 7. How the site grew (git history)

| Date       | Change                                                                                         |
| ---------- | ---------------------------------------------------------------------------------------------- |
| 2026-11-12 | First commit: README, icon, landing page, privacy policy                                       |
| 2026-11-13 | Privacy policy details; code cleanup; icon links                                               |
| 2026-11-17 | Crash reporting details; 404 page; support page                                                |
| 2026-11-18 | Email confirmation page (`/confirmed/`)                                                        |
| 2026-11-27 | Privacy policy: images and pages data; updates section                                         |
| 2026-12-01 | Windows status; placeholder audit; "What's new" page and footer link; beta links to TestFlight |
| 2026-12-10 | iPhone and Mac links point to the App Store                                                    |

## 8. What really happened (from past session logs)

Found in the Claude Code session logs for `notes-taker` (2026-11-13) and in `.taste-skill/` in this repo.

### Superpowers was not what made the site

Superpowers skills were used in that session, but for other work:

- `superpowers:brainstorming` for the app's onboarding;
- `superpowers:writing-plans` for app tasks.

**The skill that designed the site is `design-taste-frontend`** (at `~/.claude/skills/design-taste-frontend/`). It isn't part of Superpowers.

### The real order of events, all on 2026-11-13

1. **Morning: store images first.** The App Store, Play and Microsoft Store images were made and reviewed one by one.
2. **08:59: a rejection that set the style.** "i do not like the background on logos box and poster. looks ai slop." The blurred gradient went, and flat yellow with a huge lifted corner replaced it. That poster later became the model for the website.
3. **09:12: a seven-word prompt.** "landing page design for weave site. current: [screenshot]". The prompt itself was tiny. The skill did the thinking.
4. **The skill's script dealt the directions.** It ran:

   ```sh
   S=~/.claude/skills/design-taste-frontend
   node $S/scripts/draw.mjs --sector consumer-app \
     --brief "Weave: an offline-first lists and tasks app with on-time reminders and sync between phone, Mac and PC; brand mark is a yellow square with a black lifted corner" \
     --sections showcase,features,showcase,about,cta,footer \
     --have product-ui --keep palette,type --options 3
   ```

   - The script dealt three researched directions, and `sentence-as-layout` was picked.
   - It then dealt the type, palette and section layouts from a library built from 247 real sites.
   - `--keep palette,type` kept Weave's own colours and Geist.

5. **Notes written before any layout** (`.taste-skill/notes.md`):
   - **Inventory:** 12 things only Weave has.
   - **Argument:** each section is a claim with its proof.
   - **Idea:** the lifted corner becomes the frame inside the sentence.
   - **Competitor test:** "the sentence fails with Todoist in it". If a rival's name fits, the idea is too generic.
6. **13:01: the first draft wasn't enough.** "its good but not tasteful, i liked your preview assets. it was really good." That feedback is why `HANDOVER.md` tells the site to copy the store images: real screens, one marked word, one colour per section.
7. **Checked in a real browser.** `inspect.mjs` took screenshots at 1440, 768 and 390 px. They are saved in `.taste-skill/inspect/` along with `report.json`.

### Why it's hard to recreate by hand

The creativity didn't come from one clever prompt. It came from three things working together:

1. **A skill that refuses defaults.** A script deals the directions and a browser checks the rules, so the model can't fall back on "average landing page".
2. **An idea taken from the product itself.** The logo's lifted corner and the App Store line. Nothing generic.
3. **Your blunt taste calls at the right moments:** "looks ai slop", "good but not tasteful", "i liked your preview assets". Each one pushed it further.

### Recipe to do it again (any product, any theme)

1. Make or collect real screens of the product first, with believable sample data.
2. Lock the brand: logo, two or three colours, one font.
3. Run `/design-taste-frontend` with a short brief and a screenshot of the current page.
4. Let it write the inventory, argument and idea notes. Check the idea with the competitor test.
5. Pick one direction from the three it deals, and keep your palette and type.
6. Review the first draft honestly. Say what feels generic, and point at work of yours you already like.
7. Run its `lint.mjs` and `inspect.mjs`, then look at every screenshot before calling it done.

## In short

It looks good mostly because the inputs were good:

- a strict brief written before any design;
- a locked brand: one logo, one font, a handful of colours;
- store art that was already liked, and a clear list of what was rejected;
- real app screens instead of invented ones;
- copy kept true to the app at every step.
