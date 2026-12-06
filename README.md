# Olive GPT Archive

Every Olive GPT game in one place, behind a members-only login, with a live chat you can slide open on the left.

**Live site:** https://olivergptreal.github.io/olive-gpt-archive/

## What's inside

- **Login first:** opening the site asks for a username and password. New visitors create an account (username + password, confirmed twice). Tick *Keep me signed in* to skip the login on that device; otherwise you're asked again next time you open the site.
- **Game library:** each game has its own cover picture, genre filter and search. Games open in a full-screen player with a back button; OliveCord opens in a new tab.
- **Themes:** click the palette button (top right, or the olives under the login box) to switch between Olive, Midnight, Grape, Ember, Ocean, Black Olive and Light. The olive logo and browser-tab icon recolor to match, and your pick is saved on that device.
- **Archive Chat:** click **Chat** (top left) to open the chat drawer on the left side. It stays available while you play.
  - Upload your own profile picture and set a display name (click your avatar, top right → *Edit profile*).
  - Messages are deleted after **20 days**.
  - You can delete your own messages. The admin account **@olivergptmain** can delete anyone's.
  - Spam guard: more than 5 messages in 10 seconds gives a 60-second timeout.

## Games

| Game | File |
| --- | --- |
| Haunted GPT House | `games/haunted-gpt-house.html` |
| Strikepoint | `games/strikepoint.html` |
| Hearthside | `games/hearthside.html` |
| Need for Speed Oliver | `games/need-for-speed-oliver.html` |
| Bro Theft Wars | `games/bro-theft-wars.html` |
| Olive Kart | `games/olive-kart.html` |
| OliveKombat LLV | `games/olivekombat-llv.html` |
| Instrument Legend | `games/instrument-legend.html` |
| Overtake | `games/overtake.html` |
| Oliver GPT Flight | `games/oliver-gpt-flight.html` |
| Rocket Fling | `games/rocket-fling.html` |
| Oliver Beats | `games/oliver-beats.html` |
| Olivetomic | `games/olivetomic.html` |
| Oliver Inc. | `games/oliver-inc.html` |
| Buckshot Rouloliver | `games/buckshot-rouloliver.html` |
| No, I'm Not an Oliver | `games/no-im-not-an-oliver.html` |
| Oliver Bros | `games/oliver-bros.html` |
| Olive Wars | `games/olive-wars.html` |
| Super Oliver Grand Prix | `games/super-oliver-grand-prix.html` |
| Oliver Clicker | `games/oliver-clicker.html` |
| Oliver GPT (chatbot) | `games/oliver-gpt.html` |
| OliveCord | links to https://olivergptreal.github.io/Olivecord/ |

## Adding a game

1. Put the game's single HTML file in `games/`, e.g. `games/my-game.html`.
2. Add a cover to `covers/my-game.svg` (or `.png`/`.jpg`, 16:9) — the built-in ones are drawn by `tools/make_covers.py`.
3. Add an entry to the `GAMES` list near the top of `app.js`.
4. Bump the `?v=` number on `app.js` and `style.css` in `index.html`.

## How it works

It's a plain static site (HTML, CSS, JavaScript) on GitHub Pages. Accounts and chat run over the open [Nostr](https://nostr.com) relay network, the same way OliveCord does, so there's no server to run or pay for. Your account key is encrypted with your password before it's stored, and the same login works on any device. Chat messages carry a 20-day expiration tag; relays that support it delete them, and the site hides anything older than 20 days either way.

Good to know: the chat is public to anyone on the network who knows where to look, so don't share private info in it. The login keeps the archive's pages members-only in the browser, but the game files themselves are public on GitHub.
