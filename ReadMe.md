### Authors

* **Gaspard Pepin** - *Initial work / Author* - https://github.com/pepingaspard
* **Mathieu Phosanarack** - *Corrections & Refactoring* - https://github.com/mathieuphosa

### Requirements

- python 3.10.12
- pip 26.0.1
- openai-whisper installed with PIP (pip install openai-whisper)
- ffmpeg 4.4.2 installed with APT (sudo apt install ffmpeg) [on linux] or winget install FFmpeg [on windows]
- Nvidia graphic card for cuda optimisation

### Stats

On Ubuntu 22.04 (LXC, 4CPU, 8Go RAM, 24Go HDD), for file of 1.35min :

- base : 138Mo, ~1min, low quality
- medium : 1.5Go, ~5min, medium quality
- large : 2.88Go, ~12min, very good quality

### Version history
Version 0.3 - 30 june 2026
* Added author information
* Added documentation
* Citation is not mandatory but if you want to do so please use the one generated on the github.

Version 0.2 - 08 april 2026
* Added modified to support cuda

Version 0.1 - 26 march 2026
* Authoring of the initial script


### Additional informations
If you are not using cuda, please delete the "cuda" argument on methods whisper.load_model()

The demo file is an extract from *Des fleurs pour Algernon* written by Daniel Keyes, read purposely with hesitations and mistakes to test the whisper algorithm.

### Contact
mathieu.phosa@gmail.com