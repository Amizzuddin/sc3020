ARG REPOSITORY
ARG ROOT_DIRECTORY=/root
ARG WORKSPACE=${ROOT_DIRECTORY}/${REPOSITORY}
############################################### BASE IMAGE ###############################################
FROM ubuntu:22.04 AS base
ARG REPOSITORY
ARG WORKSPACE

ENV DEBIAN_FRONTEND=noninteractive

SHELL ["/bin/bash", "-c"]

# UPDATE and UPGRADE related
# using RUN cache to speed up and prevent fetch all of your packages from the internet each time
RUN --mount=target=/var/lib/apt/lists,type=cache,id=apt \
    --mount=target=/var/cache/apt,type=cache,id=apt \
    apt-get update

# APT PACKAGES related
RUN --mount=target=/var/lib/apt/lists,type=cache,id=apt \
    --mount=target=/var/cache/apt,type=cache,id=apt \
    apt-get install -y --no-install-recommends \
    wget \
    git \
    python3-pip

COPY requirements.txt ./
RUN --mount=type=cache,id=pip,target=/root/.cache/${REPOSITORY} \
    python3 -m pip install --upgrade -r requirements.txt

# Copy Workspace into the container
# COPY workspace /root/workspace

# Add Git autocompletion
RUN echo "source /usr/share/bash-completion/completions/git" >> ~/.bashrc

############################################### PRODUCTION IMAGE ###############################################
FROM base AS prod
ARG WORKSPACE

EXPOSE 8888

WORKDIR ${WORKSPACE}

# Add the build and remove source files
COPY sc3020_proj1.ipynb ./
COPY games.txt ./
ENTRYPOINT [ "jupyter", "notebook", "--ip", "0.0.0.0", "--port", "8888","--allow-root" ]

############################################### DEVELOPMENT IMAGE ###############################################
FROM base AS dev
ARG WORKSPACE

WORKDIR ${WORKSPACE}

# additional thing needed but should not be in production
RUN --mount=target=/var/lib/apt/lists,type=cache,id=apt \
    --mount=target=/var/cache/apt,type=cache,id=apt \
    apt-get update && apt-get install -y --no-install-recommends \
    ssh \
    cmake \
    make \
    build-essential \
    postgresql

# Set this for podman devcontainer mounting source code folder from host
# otherwise there is warning dubious ownership
RUN git config --global --add safe.directory "*"