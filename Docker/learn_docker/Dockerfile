# Created Date: Thursday, September 30th 2021, 10:00:00 pm
FROM node:21-alpine
# Create app directory
WORKDIR /usr/src/app
# Install app dependencies
COPY package*.json ./
#  Bundle app source
RUN npm install
# Bundle app source
COPY . .
# Your app binds to port 3000 so you'll use the EXPOSE instruction to have it mapped by the docker daemon
EXPOSE 3000
# Define the command to run your app using CMD which defines your runtimeb
CMD ["node", "app.js"]