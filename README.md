🌙 Dream Fields

Procedural generative landscapes created in Python using Pillow.
Each run produces a completely new, surreal scene — lakes, cities, seas, mountains, or even abstract “students staring at glowing tablets” imagery.

This project acts as a small generative-art playground for exploring visual composition, randomness, and atmospheric dream-like styles.

✨ Features

5 distinct scene types:

🏔️ Mountains

🌅 Lake

🌊 Sea

🌆 City

👩‍🎓 Students (surreal auditorium with glowing screens)

Fully algorithmic: no external assets, only math + randomness

Vertical gradients, fog layers, soft lighting

Random composition on every run

Saves output with timestamped filenames

🖼️ Examples

PNG outputs are ignored by default via .gitignore.
Remove \*.png if you want to include a gallery in the repo.

🧩 Installation

Clone the repository:

git clone <your-repo-url>
cd dream-fields

Create a virtual environment:

python -m venv .venv

Activate it:

PowerShell

.\.venv\Scripts\activate

CMD

.\.venv\Scripts\activate.bat

Install dependencies:

pip install pillow

▶️ Usage

Generate a new image:

python dream_fields.py

This will create a file like:

dream*field*<scene>\_2025xxxx.png

Each execution uses a random scene and color mood.

📁 Project Structure
dream-fields/
│
├── dream_fields.py # main generator script
├── .gitignore # ignores venv, cache, and PNG output
└── .venv/ # local virtual environment (ignored)

🚀 Possible Future Enhancements

More scene types (forest, island, desert dawn, cyberpunk)

Flow-field based compositions

Glitch / painterly / impressionistic modes

High-resolution exports (4K+)

Command-line arguments:

--scene city

--count 20

--seed 123

Web gallery (Flask or FastAPI)

📜 License

MIT License — free to use, modify, and distribute.

💬 Feedback / Ideas

If you'd like additional scene types, specific moods (dark, pastel, sci-fi, nostalgic),
or want to turn this into a more artistic engine, feel free to open an issue or reach out.
