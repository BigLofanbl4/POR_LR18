FROM python:3.12-slim
ARG VERSION
ENV VERSION=$VERSION
COPY build/rover.pyz /opt/rover.pyz
USER 10001
EXPOSE 8080
CMD ["python", "/opt/rover.pyz"]
