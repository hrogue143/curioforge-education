# CurioForge Education

[Play all six games](https://hrogue143.github.io/curioforge-education/) · [Download the offline collection](./CurioForge-Education-Offline.zip)

CurioForge Education brings six classroom review games together for Adobe 2025 practice. Select a program on the homepage to launch a game in that edition, or choose **All programs** to browse the collection.

## Share with a class

| Focus | Games |
| --- | --- |
| [Photoshop](https://hrogue143.github.io/curioforge-education/?program=ps) | MazeLab, Layer Logic, Menu Madness, Panel Pursuit, Toolbar Relay |
| [Illustrator](https://hrogue143.github.io/curioforge-education/?program=ai) | MazeLab, Layer Logic, Menu Madness, Panel Pursuit, Toolbar Relay |
| [InDesign](https://hrogue143.github.io/curioforge-education/?program=id) | MazeLab, Layer Logic, Menu Madness, Panel Pursuit, Toolbar Relay |
| [Premiere Pro](https://hrogue143.github.io/curioforge-education/?program=pr) | MazeLab, Toolbar Relay |
| [Design theory](https://hrogue143.github.io/curioforge-education/?program=design) | Eye for Design |

Select the CurioForge logo or **All games** to return to the homepage. The Game guide explains each activity. For offline use, extract the entire ZIP file, then open `index.html`. Keep the assets and games folders alongside the homepage.

## Maintaining the site

GitHub Pages serves the root of the `main` branch. The site uses static HTML, CSS, and JavaScript. No build or package installation is needed.

- `index.html` contains the cards and game guide.
- `style.css` and `hub.js` control layout, filtering, and preferences.
- `assets/` contains the illustrations, CurioForge mark, and Inter font with its license.
- `games/` holds playable copies that include return navigation and program selection. These files are independent of the standalone game repositories.
- `CurioForge-Education-Offline.zip` is the classroom download. Run `python3 package_offline.py` after changing any game or homepage file, then commit the updated ZIP with the changes.

Scores and settings use each browser’s local storage where supported. Different browsers, devices, and site origins keep their own data.
