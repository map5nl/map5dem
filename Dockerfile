FROM ghcr.io/prefix-dev/pixi:0.84.2-noble AS build
# Inspired by https://tech.quantco.com/blog/pixi-production/

# Copy entire GHC repo content to /app
RUN mkdir /app
COPY process /app/process
COPY catalog /app/catalog

WORKDIR /app/process

# Install deps (in /app/.pixi/).
# pixi-env.sh: to be sourced, sets all paths and more.
RUN \
  pixi install -e default --locked \
  && echo '#!/bin/bash' > /app/process/pixi-env.sh \
  && pixi shell-hook -e default -s bash --as-is >> /app/process/pixi-env.sh \
  && echo 'exec "$@"' >> /app/process/pixi-env.sh \
  && echo chmod +x /app/process/pixi-env.sh

FROM ubuntu:24.04 AS production

RUN apt update \
    && apt --no-install-recommends install -y curl \
    && apt clean \
    && apt autoremove -y  \
    && rm -rf /var/lib/apt/lists/*

# Copy entire bundle installed with Pixi plus all dependencies, including non-Python binaries in /app.
COPY --from=build /app /app

WORKDIR /app/process

ENTRYPOINT [ "/app/process/docker-entry.sh" ]
