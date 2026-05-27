ARG BUILD_FROM
FROM $BUILD_FROM

RUN apk add --no-cache \
    python3 \
    py3-pip \
    py3-pillow \
    i2c-tools \
    gcc \
    python3-dev \
    musl-dev \
    linux-headers

RUN python3 -m pip install --no-cache-dir --break-system-packages \
    luma.oled \
    psutil

WORKDIR /app
COPY ha_monitor.py ha_stats.py ha_psutil.py run.sh PixelOperator.ttf lineawesome-webfont.ttf ./
RUN chmod +x run.sh

ENTRYPOINT ["/bin/sh", "/app/run.sh"]
