FROM python:3.12-slim

WORKDIR /app
COPY pyproject.toml README.md LICENSE ./
COPY src ./src
RUN pip install --no-cache-dir .

USER 65532:65532
EXPOSE 8787
CMD ["rednote-lab", "serve", "--host", "0.0.0.0", "--port", "8787"]

