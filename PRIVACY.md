# Tinbox Privacy Policy

_Last updated: 28 November 2026_

Tinbox is a Game Boy / Game Boy Advance emulator for iPhone by Redfern's Outpost.

## What Tinbox collects

**Nothing.** Tinbox has no accounts, no analytics, no advertising, no crash reporting and no
telemetry. We do not collect, store or share any personal information.

## What stays on your device

- The game files (ROMs) you import, your in-game saves, save states, cheats, screenshots and
  settings are stored in the app's own folder on your iPhone (visible in the Files app under
  *On My iPhone › Tinbox*) or, if you choose one, in a folder you select. Deleting the app deletes
  the files in its own folder; Tinbox offers a Backup feature so you can keep a copy elsewhere.
- Motion sensor data (for games that use tilt or gyro cartridges) is used live and never stored.

## Optional network features

Tinbox only uses the network when you turn on or use one of these features:

1. **Box art** (Settings › Library › *Box art*, on by default). For games that have no cover,
   Tinbox requests an image from the open-source *libretro-thumbnails* project hosted on GitHub
   (`raw.githubusercontent.com`). The request contains only the game's file name. You can turn
   this off at any time; it is never used for anything else.
2. **Homebrew Shelf** (Settings › Library › *Homebrew Shelf*, on by default). The Shelf is a
   catalogue of free, openly licensed homebrew games. When you open the Library, Tinbox fetches
   the catalogue file, and when you browse the Shelf it fetches the cover images, from the public
   *tinbox-support* repository on GitHub (`raw.githubusercontent.com`). When you tap *Get*, the game
   file is downloaded from the address listed in the catalogue (the author's own GitHub release, or
   a copy kept in *tinbox-support*) and checked against its fingerprint before it is added to your
   library. These requests carry no account, identifier or information about you or your games;
   GitHub sees only the ordinary connection details any download involves. Turning the Shelf off
   hides it and stops the catalogue fetch.
3. **RetroAchievements** (optional sign-in). If you sign in, your username and password are sent
   directly and only to `retroachievements.org` to obtain a session token, which is stored on your
   device so you stay signed in. While you are signed in, Tinbox then sends gameplay progress to
   `retroachievements.org` so achievements can unlock on your account: a hash (fingerprint) of each
   game you open or look up from the library, which achievements you earn and when, the times and
   scores you submit to leaderboards (hardcore mode only), and a short "now playing" status every
   couple of minutes while a game is running. No game files, saves or screenshots are sent, and
   nothing is sent while you are signed out. Signing out deletes the token and stops all of this.
   RetroAchievements' own privacy policy applies to their service.

No other servers are contacted. Tinbox never uploads your games or saves.

## Camera

If you play a **Game Boy Camera** cartridge, Tinbox asks for camera permission the first time the
cartridge requests a frame. Camera frames are handed directly to the emulated cartridge on your
device, exactly like pointing the original hardware at something. Nothing is stored by Tinbox
(the game itself saves its photos into its own battery save) and nothing ever leaves your phone.
No other feature uses the camera.

## Children

Tinbox does not knowingly collect any information from anyone, including children.

## Changes

If this policy changes, the new version will be published at the same address and the date above
updated.

## Contact

Open an issue at https://github.com/RedfernsOutpost/tinbox-support or email the address shown on the support page
listing.
