# CurioForge Education

[Play all seven games](https://hrogue143.github.io/curioforge-education/) · [Download the offline collection](./CurioForge-Education-Offline.zip)

CurioForge Education brings seven classroom review games together for Adobe 2025 practice. Select a program on the homepage to find games for that edition, or choose **All programs** to browse the collection. Shady Shortcuts opens its own program selector; the other Adobe games open the selected edition directly.

## Share with a class

| Focus | Games |
| --- | --- |
| [Photoshop](https://hrogue143.github.io/curioforge-education/?program=ps) | MazeLab, Layer Logic, Menu Madness, Panel Pursuit, Toolbar Relay, Shady Shortcuts |
| [Illustrator](https://hrogue143.github.io/curioforge-education/?program=ai) | MazeLab, Layer Logic, Menu Madness, Panel Pursuit, Toolbar Relay, Shady Shortcuts |
| [InDesign](https://hrogue143.github.io/curioforge-education/?program=id) | MazeLab, Layer Logic, Menu Madness, Panel Pursuit, Toolbar Relay, Shady Shortcuts |
| [Premiere Pro](https://hrogue143.github.io/curioforge-education/?program=pr) | MazeLab, Toolbar Relay, Shady Shortcuts |
| [Design theory](https://hrogue143.github.io/curioforge-education/?program=design) | Eye for Design |

Select the CurioForge logo or **All games** to return to the homepage. The Game guide explains each activity. For offline use, extract the entire ZIP file, then open `index.html`. Keep the assets and games folders alongside the homepage.

## Maintaining the site

GitHub Pages serves the root of the `main` branch. The site uses static HTML, CSS, and JavaScript. No build or package installation is needed.

- `index.html` contains the cards and game guide.
- `style.css` and `hub.js` control layout, filtering, and preferences.
- `assets/` contains the illustrations, CurioForge mark, and Inter font with its license.
- `games/` holds playable copies that include return navigation and program selection. The original six games launch from this folder. The online Shady Shortcuts card links to [its standalone site](https://hrogue143.github.io/curioforge-shady-shortcuts/), so it stays current with that game's repository.
- `games/shady-shortcuts.html` is a self-contained offline snapshot of [Shady Shortcuts](https://github.com/hrogue143/curioforge-shady-shortcuts) at commit `93fc9b5a52be0c4602def7e795d8edcd27efa202`. To refresh it, run that repository's `bundle.py` and change its homepage link to `../index.html`. The packager uses the card's `data-offline-href` for the ZIP, leaving the online destination unchanged. `data-program-picker="true"` keeps homepage filters from adding unsupported program parameters.
- `CurioForge-Education-Offline.zip` is the classroom download. Run `python3 package_offline.py` after changing any game or homepage file, then commit the updated ZIP with the changes.

Scores and settings use each browser’s local storage where supported. Different browsers, devices, and site origins keep their own data.
