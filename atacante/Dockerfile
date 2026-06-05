FROM ubuntu:22.04

# Evitar prompts interactivos durante la instalacion
ENV DEBIAN_FRONTEND=noninteractive

# Instalar dependencias
RUN apt-get update && apt-get install -y \
    nmap \
    tshark \
    tcpdump \
    iproute2 \
    net-tools \
    curl \
    python3 \
    python3-pip \
    mosquitto-clients \
    && rm -rf /var/lib/apt/lists/*

# Instalar librerias Python
RUN pip3 install --no-cache-dir paho-mqtt scapy

WORKDIR /scripts
