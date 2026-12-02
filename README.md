# Justin Allen | ECE 1100 ePortfolio

A Streamlit portfolio with Georgia Tech navy and gold styling, a five-year EE
roadmap, and three project detail pages.

## Run in VS Code

Open this folder in VS Code. In the terminal, run:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Edit the content

- **About, experience, and skills** live in `content/profile.py`.
- **Roadmap years** live in `content/roadmap.py`. Keep `assets/roadmap.svg`
  in sync if the year labels or themes change.
- **Project descriptions** live in `content/projects.py`. Add genuine app
  screenshots as `assets/spider-man.png` or
  `assets/ece-portfolio.png` to display them on the matching pages.
- **Resume** displays and downloads `assets/Justin-Allen-Resume.pdf` when present.
  Use a public-facing copy with private contact details removed.
- **Contact** reads public email and LinkedIn values from
  `content/contact.py`.
- **Discovery Project** reads the feature from `content/discovery_showcase.md`.
  The page labels the blue → yellow → red → blue sequence as the intended design
  and labels the current build as a prototype under test.
  Its documentation includes the supplied Tinkercad screenshot, breadboard
  photo, and test video. Add or replace original media in
  `assets/discovery/` using these names, or change the filename and caption pairs
  in `DISCOVERY_PHOTOS` in `content/projects.py`.
  - `tinkercad-circuit.png` for the actual Tinkercad circuit screenshot.
  - `arduino-breadboard.png` for the Arduino and breadboard photo.
  - `prototype-demo.mp4` for the test video, converted from the original MOV
    to a smaller browser-compatible MP4. This can also be an image
    by changing the filename in `DISCOVERY_PHOTOS`.
  The gallery displays placeholders until the files exist. Add at least one
  original project photo or video before submission.

The draft exceeds 1,000 words across the public pages, including the five
selectable roadmap years. Its visuals are the supplied portrait, two program
photos from the CS 1301 portfolio, and two original diagrams. If the rubric
requires five photographs or screenshots specifically, add two real project
screenshots or original photos. Review all images and first-person reflections
before sharing the site.

## Update the live app

Streamlit Community Cloud deploys `app.py` from the `main` branch of
`jallen071107-glitch/ece1100-eportfolio`. Update the repository with the
revised files, then verify the changes at the live site. The app needs no
secrets or database.
