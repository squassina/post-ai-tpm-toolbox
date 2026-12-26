FROM node:24-trixie-slim@sha256:83079001d4ca6bf276035aa1c7b819b9542fc87a858a4fdc52ccc014bbf92143

# The snapshot date fixes the versions of git, curl, pipx and everything they need.
RUN sed -i -e 's|http://deb.debian.org/debian-security|http://snapshot.debian.org/archive/debian-security/20261201T000000Z|' \
    -e 's|http://deb.debian.org/debian$|http://snapshot.debian.org/archive/debian/20261201T000000Z|' /etc/apt/sources.list.d/debian.sources \
  && apt-get -o Acquire::Check-Valid-Until=false update \
  && apt-get install -y --no-install-recommends ca-certificates curl git pipx \
  && rm -rf /var/lib/apt/lists/*

RUN npm install -g @anthropic-ai/claude-code@2.1.335
RUN PIPX_HOME=/opt/pipx PIPX_BIN_DIR=/usr/local/bin pipx install specify-cli==1.4.7

# Add-ons. The user settings below turn them on, and the modes keep them quiet until someone asks.
RUN export CLAUDE_CONFIG_DIR=/tmp/build CLAUDE_CODE_PLUGIN_CACHE_DIR=/opt/claude-seed CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1 \
  && claude plugin marketplace add JuliusBrussee/caveman#v5.1.0 \
  && claude plugin install caveman@caveman \
  && claude plugin marketplace add DietrichGebert/ponytail#v5.3.3 \
  && claude plugin install ponytail@ponytail \
  && rm -rf /tmp/build \
  && chmod -R a+rX /opt/claude-seed
ENV CLAUDE_CODE_PLUGIN_SEED_DIR=/opt/claude-seed \
  CAVEMAN_DEFAULT_MODE=off \
  PONYTAIL_DEFAULT_MODE=off

# The project folder does not exist during the build, so the entrypoint copies these files into it.
RUN mkdir /opt/spec-kit && cd /opt/spec-kit \
  && specify init --here --force --non-interactive --integration claude --script sh \
  && specify extension add github \
  && chmod -R a+rX /opt/spec-kit

# On Linux, the container user needs the host user's ID to write in the project folder.
ARG HOST_UID=1000
# New storage starts as a copy of /home/node/.claude. Without the list of add-on sources there, the first
# session would not show the add-ons.
RUN usermod -u "$HOST_UID" node \
  && install -d -o node -g node /home/node/.claude /home/node/.claude/plugins /project \
  && install -o node -g node -m 644 /opt/claude-seed/known_marketplaces.json /home/node/.claude/plugins/ \
  && echo '{"enabledPlugins": {"caveman@caveman": true, "ponytail@ponytail": true}}' > /home/node/.claude/settings.json \
  && chown node:node /home/node/.claude/settings.json

USER node
WORKDIR /project
ENTRYPOINT ["sh", "-c", "[ -d .specify ] || cp -r --update=none /opt/spec-kit/. . ; exec \"$@\"", "--"]
CMD ["claude"]
