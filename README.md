# Survival app

A self-sufficiency and first aid app for a group of households, based on UK guidance. It works offline and installs on phones and computers.

> **The first aid hasn't been checked by a clinician.** It follows published guidance, mostly from the UK, but it doesn't replace training. The steps for when you can't reach 999 lean on Red Cross and mountain rescue guidance, some of it written for trained rescuers. In an emergency, call 999.

## What's in it

- Home shows what to do now: this month's get-ready jobs, or today's jobs once Day 1 is set
- First aid and survival lessons, grouped by what's wrong or what you're trying to do, with animations, quizzes and scenarios
- An Emergency button that asks if you can get through to 999. Yes gives the usual steps, your address and a timeline for the ambulance crew. No gives steps that don't wait for an ambulance, then what to do over the next hours. Both can read themselves aloud, and CPR keeps its own beat
- The plan, a page for each home, a day-by-day tracker, a job rota and a practice day
- Stores, a shopping list, meals, use-by dates and checklists
- Growing calendar, crop planner, rainwater planner and wild food guide
- "Could we survive?", a game. Pack a handcart, walk 186 miles from Leicester to the farm, pick up friends on the way, then last a year. It has 78 questions drawn from the lessons, about 100 random events, and links that let a friend play the same trail with the same luck
- A care record for looking after someone: one tap notes the time, and it works out danger signs and what's overdue
- Four sets of cards to swipe through or print, including one for when nobody can come
- A map with GPS, your homes and the nearest A&Es. Save an area on wifi, then see where you are and search it with no signal
- A compass, with the sun and stars to check it by
- A short welcome on the first visit, and settings for your home, text size and battery saver

## Folders

| Path | What it is |
| --- | --- |
| `src/` | The files to edit. Plain HTML, CSS and JavaScript, with no packages to install |
| `docs/` | The finished app, made by `build.py`. Don't edit it by hand |
| `build.py` | Turns `src/` into `docs/` |

| File in `src/` | What it holds |
| --- | --- |
| `index.html` | Styles, page layouts, most of the app's logic and the first set of first aid lessons |
| `more.js`, `adult.js` | First aid lessons, scenarios, sources and the Emergency button's choices |
| `emerg.js` | The Emergency screens, and what changes in each lesson when nobody can come |
| `care.js` | The care record and its danger signs |
| `map.js` | The offline map, GPS and saved places |
| `photos.js`, `photos/` | Real photos, who took them and their licences |
| `compass.js` | The compass, and where the sun and Plough are |
| `survive.js` | The plan, survival skills, checklists and growing calendar |
| `extra.js` | More skills, meals, wild food and the practice day |
| `long.js` | Long-term skills, the day-by-day tracker and crops |
| `ready.js` | "Get ready" jobs, the job rota's jobs, search words and more lessons |
| `homes.js` | Hospitals, flood areas and routes for each home, and the map areas people can save |
| `films.js`, `films2.js`, `films3.js` | Drawn animations, for battery saver |
| `films4.js` | The “Watch it” films, made from the 3D pictures |
| `art/` | The pictures: big ones, small ones for lists in `art/s/`, and the house and garden in `art/house/` |
| `pics3.js` | Which 3D picture goes with which step, and the labels drawn on top of each one |
| `kit.js`, `props.js` | The drawing kit: people who can be posed, everyday objects, places and light |
| `scene1.js` to `scene4.js` | The simple drawing for every step, used by battery saver |
| `art.js`, `house.js`, `tools.js` | Show a 3D picture, or the drawing if battery saver is on or the picture is missing |
| `game.js` | The game: rules, questions and screens |
| `trail.js` | The road in the game: route, packing list, random events and scenery |
| `cards.js`, `shop.js` | Cards and shopping list |

## How it's organised

There are six tabs: Home, Plan, Map, Skills, First aid and Stores. Each section has up to five tabs of its own, and a tab with more than one page shows them as a second row. The Search page lists every page.

All of that comes from three tables near the top of the script in `index.html`. `PG` names each page and says what it's for, `SEC` puts pages into sections and tabs, and `GA` and `GS` group the lessons. Change those and the menus, Search and "Next lesson" links follow.

## Make a change

1. Edit the files in `src/`.
2. Run `python3 build.py`. It needs Python 3.8 or later and nothing else.
3. Open `docs/index.html` to check it.
4. Commit both `src/` and `docs/`.

The four card PDFs are made separately, so they don't update when the lessons, pictures or plan change.

## The pictures

The step pictures, the meals, the house on Home and the game’s road are 3D pictures, made for this app in [Blender](https://www.blender.org/). Berries, mushrooms and a few others are real photos. The app saves them all in the background the first time it's opened, about 43 MB, so they work with no signal. Settings shows how far it's got. Battery saver uses the simple drawings in `scene1.js` to `scene4.js` instead.

The “Watch it” films use the same pictures with a slow camera move. 49 of the actions really move, like chest compressions and the recovery position: each is a still picture and a sheet of frames in `src/art/c/`. `films4.js` says which steps use them, how they move, and what's written on top. The drawn films in `films.js`, `films2.js` and `films3.js` are for battery saver.

The road in the game is built from layers in `src/art/road/`: skies, hills for each season, the places on the way, and walking strips of eight frames. `trail.js` puts them together.

Changing a drawing doesn't change its picture. To go back to the drawing for one step, take its line out of `i` in `pics3.js`.

None of the people are real, and nobody medical has checked how they're posed. What the pictures were made with:

- People: [MakeHuman](https://static.makehumancommunity.org/) (CC0)
- Rooms, objects, textures and light: [Poly Haven](https://polyhaven.com/) and [ambientCG](https://ambientcg.com/) (CC0)
- Sharper faces: [GFPGAN](https://github.com/TencentARC/GFPGAN) (Apache 2.0)

## Map data

The map uses [OpenFreeMap](https://openfreemap.org) tiles, made with the [OpenMapTiles](https://www.openmaptiles.org/) layout from [OpenStreetMap](https://www.openstreetmap.org/copyright) data. OpenFreeMap allows saving areas for offline use up to 3,000 tiles and 50 MB per download, with 4 requests at a time, started by the person using the app. `map.js` keeps to that, so keep any area you add to `homes.js` small. The credit on the map has to stay.

## Photos

The photos come from [Wikimedia Commons](https://commons.wikimedia.org/) and belong to the people who took them. Each one keeps its own licence, listed in `src/photos.js` and in the app under "Where this comes from". They've been cropped and made smaller.

## Put it online

Host the contents of `docs/` on any site that uses https. Then open it on each phone and choose Add to Home Screen or Install.

With GitHub Pages: open the repository's Settings, choose Pages, and publish from the `main` branch and the `/docs` folder.

If you host it at a different address, change `SITE` at the top of `build.py` first, so shared links show their picture.

`src/` is the version that runs inside Claude, where saving PDFs and sharing with the group work differently.

## Good to know

- Progress, stores, notes and household info stay on each device. None of it is in this repository.
- Don't commit backup codes from the app. They can include allergies, medicines and house notes.
- The guidance was last checked on 29 December 2026.
- The plan, homes and routes are written for one group. To use the app for your own, change `src/survive.js` and `src/homes.js`, and the home names in `src/index.html`. The map is drawn in `src/house.js`.
- The font is Archivo, under the licence in `src/assets/archivo-LICENSE.txt`.

Made with Claude.
