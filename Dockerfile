ARG REPOSITORY
ARG WORKSPACE
ARG TPCH_KIT_DIRECTORY
############################################### BASE IMAGE ###############################################
FROM ubuntu:22.04 AS base
ARG REPOSITORY
ARG WORKSPACE

ARG TPCH_KIT_DIRECTORY

ENV DEBIAN_FRONTEND=noninteractive

SHELL ["/bin/bash", "-c"]

RUN echo alias ll=\'ls -alF\' >>  ~/.bashrc

# UPDATE and UPGRADE related
# using RUN cache to speed up and prevent fetch all of your packages from the internet each time
# RUN --mount=target=/var/lib/apt/lists,type=cache,id=apt \
#     --mount=target=/var/cache/apt,type=cache,id=apt \

# Install locales package (For Project2)
RUN --mount=target=/var/lib/apt/lists,type=cache,id=apt \
    --mount=target=/var/cache/apt,type=cache,id=apt \
    apt-get update && apt-get install -y --no-install-recommends \
    locales
RUN echo "en_US.UTF-8 UTF-8" > /etc/locale.gen && locale-gen

# Set the environment variables (For Project2)
ENV LANG=en_US.UTF-8
ENV LANGUAGE=en_US:en
ENV LC_ALL=en_US.UTF-8

# APT PACKAGES related
RUN --mount=target=/var/lib/apt/lists,type=cache,id=apt \
    --mount=target=/var/cache/apt,type=cache,id=apt \
    apt-get update && apt-get install -y --no-install-recommends \
    python3-pip \
    curl \
    graphviz \
    libpq-dev \
    build-essential \
    gnupg2 \
    lsb-release \
    python3-dev \
    python3-tk

COPY requirements.txt ./
RUN --mount=type=cache,id=pip,target=/root/.cache/${REPOSITORY} \
    python3 -m pip install --upgrade -r requirements.txt

RUN curl -fsS https://www.pgadmin.org/static/packages_pgadmin_org.pub | gpg --dearmor -o /usr/share/keyrings/packages-pgadmin-org.gpg
RUN echo "deb [signed-by=/usr/share/keyrings/packages-pgadmin-org.gpg] https://ftp.postgresql.org/pub/pgadmin/pgadmin4/apt/$(lsb_release -cs) pgadmin4 main" > /etc/apt/sources.list.d/pgadmin4.list

# pgadmin4 related
RUN --mount=target=/var/lib/apt/lists,type=cache,id=apt \
    --mount=target=/var/cache/apt,type=cache,id=apt \
    apt-get update && apt-get install -y --no-install-recommends \
    pgadmin4 \
    libnss3 \
    libatk1.0-0 \
    libgbm-dev \
    libgtk-3-0 \
    libasound2 \
    xvfb

RUN ln -s /usr/pgadmin4/bin/pgadmin4 /usr/local/bin/pgadmin4

# tpch_kit related
RUN mkdir -p ${TPCH_KIT_DIRECTORY}
COPY external/tpch_kit ${TPCH_KIT_DIRECTORY}
RUN cd ${TPCH_KIT_DIRECTORY}/dbgen && make MACHINE=LINUX DATABASE=POSTGRESQL 

COPY scripts/generate_tpch_data /usr/local/bin/generate_tpch_data

############################################### PRODUCTION IMAGE ###############################################
FROM base AS prod
ARG WORKSPACE

# Project1 related items
# EXPOSE 8888

## Add the build and remove source files
# COPY assignments/project1/sc3020_proj1.ipynb ./assignments/project1/
# COPY assignments/project1/games.txt ./assignments/project1/
# ENTRYPOINT [ "jupyter", "notebook", "--ip", "0.0.0.0", "--port", "8888","--allow-root" ]

# Project2 related items
WORKDIR ${WORKSPACE}

COPY assignments/project2 ./assignments/project2
ENV PYTHONPATH=${WORKSPACE}/assignments/project2

ENTRYPOINT [ "python3", "assignments/project2/project.py" ]

# Project2 related items
RUN generate_tpch_data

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
    build-essential\
    git

# Set this for podman devcontainer mounting source code folder from host
# otherwise there is warning dubious ownership
RUN git config --global --add safe.directory "*"

# Add Git autocompletion
RUN echo "source /usr/share/bash-completion/completions/git" >> ~/.bashrc

# Add Docker autocompletion (NOTE: This requires that host have installed docker)
RUN echo "source /usr/share/bash-completion/completions/docker" >> ~/.bashrc