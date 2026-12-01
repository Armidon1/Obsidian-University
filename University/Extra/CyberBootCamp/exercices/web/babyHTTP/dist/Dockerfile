FROM python:3.10

WORKDIR /app
COPY . /app
RUN pip install -r requirements.txt
RUN pip install requests
EXPOSE 1336
CMD [ "python3", "app.py" ]