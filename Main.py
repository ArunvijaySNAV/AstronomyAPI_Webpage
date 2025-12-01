import requests
import os
import streamlit as st

# prepare API key and API url
URL = "https://api.nasa.gov/planetary/apod?api_key=97I3zoAhSMaF7FDmVzomphr6ViG1X73drnnRKRaW"


# Backend [requests, DataContent,
#          imageLink, description]

# get the requests data as dictionary
response = requests.get(URL)
Data_content = response.json()

# Extract the Data
title = Data_content['title']
media_type = Data_content['media_type']
URL_link = Data_content['url']
image_link = Data_content['hdurl']
description = Data_content['explanation']

# get the request for the image URL
image_response = requests.get(URL_link)
image_content = image_response.content


# file to download a image from the URL_link
with open("image.jpg", "wb") as file:
    file.write(image_content)


# Frontend [header, write,
#                image]


st.header(title)

if not os.path.exists("image.jpg"):
    st.info("Oops! image does not exists...")
else:
    st.image("image.jpg")

st.write(description)