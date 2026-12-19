FROM cyberbotics/webots:R2025a-ubuntu22.04
USER root
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 python-is-python3 xvfb xauth libgl1-mesa-dri && rm -rf /var/lib/apt/lists/*
ENV LIBGL_ALWAYS_SOFTWARE=1 PATH="/usr/local/webots:$PATH"
WORKDIR /lab
COPY sim/worlds worlds
COPY sim/controllers controllers
COPY app/motion.py controllers/drive/
ENTRYPOINT ["xvfb-run", "-a", "webots", "--batch", "--mode=fast", "--no-rendering", "--stdout", "--stderr", "/lab/worlds/track.wbt"]
