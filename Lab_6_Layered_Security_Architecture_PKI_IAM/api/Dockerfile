FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir "pyjwt[crypto]==2.14.0" \
    && useradd -r -u 10001 -g users -M -s /usr/sbin/nologin app
COPY --chown=10001:100 /app.py .
EXPOSE 8000
HEALTHCHECK --interval=5s --timeout=3s CMD python -c "import urllib.request;urllib.request.urlopen('http://localhost:8000/health')"
USER 10001
CMD ["python", "app.py"]
