# Usa la imagen base de Python 3.12.1-slim
FROM python:3.12.1-slim

# Instala las dependencias del sistema necesarias
RUN apt-get update && apt-get install -y --no-install-recommends \
    unixodbc-dev \
    gcc \
    bzip2 \
    g++ \
    git \
    graphviz \
    libgl1-mesa-glx \
    libhdf5-dev \
    openmpi-bin \
    wget \
    python3-tk \
    curl \
    gnupg \
    locales \
    make \
    zbar-tools \
    libzbar0 && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Establece el directorio de trabajo
WORKDIR /app

# Copia el archivo de dependencias al contenedor
COPY ./dependencias.txt /app/dependencias.txt

# Instala las dependencias usando pip
RUN pip install --no-cache-dir --upgrade -r /app/dependencias.txt

# Copia todo el código fuente al contenedor
COPY . /app

# Expone el puerto en el que se ejecutará la aplicación
EXPOSE 9001

# Comando por defecto para ejecutar la aplicación
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
