FROM python:3.10-slim as python-base

LABEL maintainer="Ali Alfredji <alfredjiali@gmail.com>"

# ensure local python is preferred over distribution python
ENV PATH /usr/local/bin:$PATH

# http://bugs.python.org/issue19846
# > At the moment, setting "LANG=C" on a Linux system *fundamentally breaks Python 3*, and that's not OK.
ENV LANG C.UTF-8

ENV POETRY_HOME="/opt/poetry" \
    # make poetry create the virtual environment in the project's root
    # it gets named `.venv`
    POETRY_VIRTUALENVS_IN_PROJECT=true \
    # do not ask any interactive question
    POETRY_NO_INTERACTION=1 \
    # this is where our requirements + virtual environment will live
    PYSETUP_PATH="/opt/pysetup" \
    VENV_PATH="/opt/pysetup/.venv"

# prepend poetry and venv to path
ENV PATH="$POETRY_HOME/bin:$VENV_PATH/bin:$PATH"

# System dependency
RUN apt-get update && apt-get install bash --yes  \
    && apt-get install curl --yes \
    && apt-get install procps --yes \
    && apt-get install nano --yes

#RUN /usr/local/bin/python -m pip install --upgrade pip

# install Poetry
RUN curl -sSL https://install.python-poetry.org | python3

# Copy using poetry.lock* in case it doesn't exist yet
COPY ./pyproject.toml ./poetry.lock* /app/

WORKDIR /app/

# Copy all files into the app folder
COPY ./src /app/src

# Copy README, required to install poetry scripts
COPY ./README.md /app/

# Install the project dependecies using Poetry
RUN poetry install --no-interaction && rm -rf ~/.cache/pypoetry/{cache,artifacts}

FROM python-base as test

COPY ./tests /app/tests

ENTRYPOINT ["poetry", "run", "python3", "-m", "pytest", "-vv"]

FROM python-base as runtime

ENTRYPOINT ["poetry", "run", "python3", "-m","src.main", "worker"]
