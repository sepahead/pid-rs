FROM ubuntu@sha256:541f4bc68ba6724c7bbf055e3f8e9fd1be134f690a5521a22e7904249ed82f09
ENV DEBIAN_FRONTEND=noninteractive TZ=UTC LC_ALL=C.UTF-8
RUN apt-get -o Acquire::Retries=3 update && apt-get install -y --no-install-recommends librsvg2-bin poppler-utils fonts-dejavu-core fonts-liberation fontconfig python3 python3-pil
