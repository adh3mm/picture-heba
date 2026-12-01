# picture heba

A portrait that builds itself out of characters.

- `index.html`: open in a browser. Animates the ASCII art (also in `portrait.txt`) onto a canvas.
- `ascii-portrait.mp4`: the 7 second vertical video.
- `make_video.py`: `python3 make_video.py photo.jpg` renders frames to /tmp/fr (Pillow, numpy). Then: `ffmpeg -framerate 24 -i /tmp/fr/%04d.png -c:v libx264 -pix_fmt yuv420p out.mp4`. The crop box is tuned to the original photo.
