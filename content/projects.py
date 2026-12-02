PROJECTS = {
    "discovery": (
        "Arduino Pedestrian Crossing System", "ECE 1100 · Prototype testing",
        "A button-controlled traffic signal using an Arduino Uno R3 and three LEDs.",
        "",
    ),
    "spider-man": (
        "Spider-Man Fan Survey & Dashboard", "CS 1301 · Interactive web apps",
        "An eight-question fan survey and a dashboard for comparing responses and game data.",
        """
        I wanted to see if I could make a survey that was fun to fill out and still
        left me with data I could use. The questions range from favorite actors and
        movies to how familiar someone is with Spider-Man. Each submission goes
        into a CSV file that the dashboard reads back.

        The game data is separate from the survey responses. On the Visuals page,
        you can compare activities across game districts or look at fan answers by
        group. I put the average and median next to the charts so the numbers make
        sense without digging through the raw data.
        """,
    ),
    "ece-portfolio": (
        "Engineering Portfolio", "Streamlit",
        "The site you’re on now, built with Python and Streamlit.",
        """
        I wanted this site to be easy to update as I get further into EE. The
        page layouts are separate from the writing, so I can add a project photo
        or change a description without rebuilding the page. Each project has its
        own link, which makes it easier to share one thing I worked on.

        On the first version, the homepage got crowded with the sidebar open.
        I adjusted the layout so the text and portrait can stack when there’s
        less room. The five-year roadmap is another part I expect to revisit as
        I take more classes and get a better idea of the work I enjoy.
        """,
    ),
}

# Replace these filenames with original media stored in assets/discovery/.
# Images use st.image. MP4, MOV, WEBM, and M4V files use st.video.
DISCOVERY_PHOTOS = [
    ("tinkercad-circuit.png", "My circuit in Tinkercad, with the button and three LED branches."),
    ("arduino-breadboard.png", "The Arduino Uno and breadboard setup during testing."),
    ("prototype-demo.mp4", "Prototype test showing the blue, yellow, and red LEDs changing."),
]
