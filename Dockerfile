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
# RUN --mount=target=/var/lib/apt/lists,type=cache,id=apt \
#     --mount=target=/var/cache/apt,type=cache,id=apt \
    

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
    python3-dev

COPY requirements.txt ./
RUN --mount=type=cache,id=pip,target=/root/.cache/${REPOSITORY} \
    python3 -m pip install --upgrade -r requirements.txt

RUN curl -fsS https://www.pgadmin.org/static/packages_pgadmin_org.pub | gpg --dearmor -o /usr/share/keyrings/packages-pgadmin-org.gpg
RUN echo "deb [signed-by=/usr/share/keyrings/packages-pgadmin-org.gpg] https://ftp.postgresql.org/pub/pgadmin/pgadmin4/apt/$(lsb_release -cs) pgadmin4 main" > /etc/apt/sources.list.d/pgadmin4.list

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
    # libatk-bridge2.0-0 \
    # libcups2 \
    # libxcomposite1 \
    # libxrandr2 \
    # libxdamage1 \
    # libpango-1.0-0 \
    # libxshmfence1 \
    # 

RUN ln -s /usr/pgadmin4/bin/pgadmin4 /usr/local/bin/pgadmin4

############################################### PRODUCTION IMAGE ###############################################
FROM base AS prod
ARG WORKSPACE

EXPOSE 8888

WORKDIR ${WORKSPACE}

# Add the build and remove source files
COPY assignments/project1/sc3020_proj1.ipynb ./assignments/project1/
COPY assignments/project1/games.txt ./assignments/project1/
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
    build-essential\
    git

# Set this for podman devcontainer mounting source code folder from host
# otherwise there is warning dubious ownership
RUN git config --global --add safe.directory "*"

# Add Git autocompletion
RUN echo "source /usr/share/bash-completion/completions/git" >> ~/.bashrc

# Add Docker autocompletion (NOTE: This requires that host have installed docker)
RUN echo "source /usr/share/bash-completion/completions/docker" >> ~/.bashrc