# Vulkan runner for relift diagnostic runs on cluster GPU nodes.
# Debian slim, not Alpine: the guest game binaries are glibc.
FROM debian:trixie-slim@sha256:8aa5a7bf5a1955bddbe7d74fcdd0b91ab30e74362a8b73af672b0481b35b44a0
RUN apt-get update \
 && apt-get install -y --no-install-recommends libvulkan1 libegl1 libx11-6 libxext6 vulkan-tools util-linux tar \
 && rm -rf /var/lib/apt/lists/*
# libGLX_nvidia (the ICD) links libX11 and libXext and loads libEGL.
# The NVIDIA container runtime injects the driver libraries and the Vulkan ICD at start.
ENV NVIDIA_DRIVER_CAPABILITIES=compute,graphics,utility
CMD ["sleep", "infinity"]
