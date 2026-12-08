# Vulkan runner for relift diagnostic runs on cluster GPU nodes.
# Debian testing slim, not Alpine: the guest game binaries are glibc and need
# GLIBC_2.43 (trixie has 2.41).
FROM jacob.pub/docker.io/library/debian:testing-slim@sha256:501494a9e260de3e9e8989acab51064bbf4235f10cca22957df12d89f3023e12
RUN apt-get update \
 && apt-get install -y --no-install-recommends libvulkan1 libegl1 libx11-6 libxext6 vulkan-tools util-linux tar libopus0 procps \
 && rm -rf /var/lib/apt/lists/*
# libGLX_nvidia (the ICD) links libX11 and libXext and loads libEGL.
# The NVIDIA container runtime injects the driver libraries and the Vulkan ICD at start.
ENV NVIDIA_DRIVER_CAPABILITIES=compute,graphics,utility
CMD ["sleep", "infinity"]
