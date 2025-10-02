# Elephants exercise

Assignment was given by Elepahts, see details below.

Link to application: 
    https://django-app-3h7bs.ondigitalocean.app/


```
credentials:
    username: chun
    password: Elly&Gil_K1ssing
```

```
endpoints:
    api/top-vegan       # get top 3
    api/                # get all
    api/[id]            # get by id
```

# Assignment details

Step 1: Create a docker container with a Django app running a SQL database

Step 2: Deploy preferably on Azure (web app service - free plan), otherwise use a comparable cloud platform like AWS. If you cannot open a (new) Azure account with free credits, try AWS which should work otherwise please contact us.

Step 3: Use OpenAI and Chatgpt to create a chatbot that asks the user what their 3 favourite foods are. This should be an open question with open answer.

Step 4: Simulate 100 conversations with between two Chatgpt instances.

Step 4.1: Chatgpt A: Ask what it's top 3 favourite foods are.
Step 4.2: Chatgpt B: Get's the question and proceeds to dynamically ("randomized") answer what it's top 3 favourite foods are
Step 4.3: Let Chatgpt A, ask the Chatgpt B instance a total of 100 times.
 
Step 5: Create an API endpoint which shows the simulated users that are vegetarian/vegan in those 100 simulated conversations and their top 3 favourite foods

Step 6: Create authentication for this API endpoint and “user” and “password”

Bonus: add any features you think are relevant or just cool
Also think about what would be a MVP type of app to show to one of our clients.

Assignment output format:

Step 7: Send us the live API endpoint with auth details.

Step 8: Share git(hub) repo link of the code you made during this assignment. You can use a public repo but avoid confidential information.

## Steps with documentation

### Step 1: Create a docker container with a Django app running a SQL database
to create a docker container running ANY sql database, I decided to use docker-compose. This allows to deploy with minimal setup for other users and easy control.

to setup django I follow the documentation on [creating a basic django app](https://docs.djangoproject.com/en/5.2/intro/tutorial01/). Connection between the container database and django app is not done in this step.

### Step 2: Deploy preferably on Azure
Azure sucks, I dont have free credits and can't renew since im not a student anymore.
I Can't even login on AWS, So I will use **Digital Ocean** :).

### Step 3,4:
To simulate the conversations I will use OpenAI. The key is provided with the assignment. The logic is implemented as a django command.
I create 1 asking bot and 1 responding bot. To make life easier I also ask the responding bot to give a formatted answer in which the choosen top 3 foods are segmented/formatted.

conversations are then saved in the database

### Step 5,6
authentication endpoints are added to the /api endpoint