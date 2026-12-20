FROM python:3.14-slim
RUN pip install mcp==2.3.0
COPY tools.py .
ENV BIND=0.0.0.0
CMD ["python","tools.py"]
