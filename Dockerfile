FROM python

WORKDIR /froggyquotes

EXPOSE 8100

COPY requirements.txt .
RUN pip install -r requirements.txt 
#install everything from requirements.txt

COPY . .
#copy everything so server can run

ENTRYPOINT [ "bash", "-c" ]
#take next line and treat as cmd command

CMD [ "uvicorn backend.api:app --host 127.0.0.1 --port 8100" ]

#docker build -t app .   
#docker run -p 8100:8100 app .