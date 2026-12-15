# --- Cloud Concepts Question 1 --- # 
#What is the core economic model of cloud computing, and how does it differ from owning your own servers?
#   Cloud computing is renting infrastructure from a certain provider instead of owning it. It differs from owning our own servers because it makes it more accisiable and takes up less local storage. 

# --- Cloud Concepts Question 2 --- # 
#What is the difference between vertical scaling and horizontal scaling? Give a concrete example of when you might choose each.
#   Vertical scaling is when machinery is upgraded (CPU, RAM and GPU) while horizontal scaling is adding more machines and spliting the work across them. Vertical scaling would be used when a database needs to be upgraded to handle larger queries faster. 
#   Horizontal scaling is used for example, during Black Friday when thousands of custmers access a store online, web servers are needed to prevent a slow down. 

#   A web app that normally handles 1,000 users per day suddenly needs to handle 100,000 after a viral product launch.
#   - Horizontal scaling. Because the web app is able to handle 1,000 a day but then increases to 10,000 so more servers (machines) are needed to split the workload. 

#   A data scientist's model training job is running too slowly, and they want a machine with a faster GPU and more RAM.
#   - Vertical scaling. Because the data scientist only needs one machine but everything else needs to be upgraded to make the GPU faster and getting more RAM. 

#   A data pipeline that processes 10 files per run now needs to process 10,000 files per run, and the work can be split across machines.
#   - Horizontal scaling. Because it will allow the files to be processed at the same time by distributing the work. 


# --- Cloud Concepts Question 3 --- # 
#Before writing your definitions, classify each item in the list below as IaaS, PaaS, SaaS, or BaaS. One sentence of reasoning is enough for each.
#Gmail
#   SaaS. It's an application that users don't need to manage anything like extra servers. 
#Azure Virtual Machines
#   IaaS. It gives virtual servers where everything can be managed by the operating system through the application. 
#AWS S3 (Simple Storage Service)
#   IaaS. a cloud storage that developers use where they can store and get data without needing any physical hardware. 
#GitHub Codespaces
#   PaaS. Gives the user a ready-to-use environment where code is the focus instead of configuring any infrastructure. 
#Snowflake
#   SaaS. Gives the user access to cloud data that can be used without needing to manage any infrastructure. 
#Supabase
#   BaaS. provides users with backend features without the users needing to build any of the services themself. 

#Now describe IaaS, PaaS, and SaaS in your own words. For each, give one example (from the lesson or the list above) and describe what you, as the developer, are responsible for managing.
#   IaaS (Infrastructure as a Service) basic infrastructure for computing buut as a virtual machine, storage and networking. An example is google compute engine. The developer is responible for setting everything up on their own computer. Installing the operating systemm, software and configure an environment.   
#   PaaS (Platform as a Service) A service application built by someone else, where the developer doesn't need to think about servers. An example is gmail. 
#   SaaS (Software as a Service) A service where a provider manages the infrastructure but the developer brings their own code. The script is deployed and the platform does everything else as well as keeping the machine running and in good shape. An example is Azure App Service. 


# --- Cloud Concepts Question 4 --- # 
#What is a managed data platform like Databricks or Snowflake, and how does it differ from using a cloud provider like AWS or GCP directly? What do you gain, and what do you give up?
#   A managed data platform doesn't require the developer to assemble their own stack from pieces, instead it pre-wires the pieces for the developer and optimizes specific data and analytics workload. Which makes is easier to start large-scale data. 
#   Using this will give up more affordable process and will result in higher costs. 

# --- Cloud Concepts Question 5 --- # 
#The lesson describes a situation where the cloud is probably not the right choice. What is that situation?
#   When the dataset fits comforably on a single machine and there are no massive compute demands it's best to do loacl processing since it is often cheaper and faster. 


## Part 2: Warmup- Cloud Landscpae ## 

# --- Cloud Landscape Question 1 --- # 
#Name the three hyperscalers. For each, write one sentence describing its primary strength and the type of organization most likely to use it.
#   - Amazon Web Services (AWS) the oldest and largest it has the broadest service catalog of any provider. The type of organization that is likely to use it is a large enterprise, or a start up. 
#   - Google Cloud Platform (GCP) the strongest in data and machine learning. The organization likely to use it is a developer that is working on large scale analytics. 
#   - Microsoft Azure a dominant provider in enterprise and government settings. The organization likely to use this are large nonprofit and public sector organizations. 

# --- Cloud Landscape Question 2 --- # 
#The lesson explains why this course switched from Microsoft Azure to Supabase. It gives three concrete reasons. Summarize each reason in your own words — one sentence each.
#   Access. Since Supabase are self-provisioned, and free while Azure can block a student for days. 
#   Pedagogical fit. Supabase stores data in a more relational database which makes it more transferable. While Azure Blob Storage stored data as opaque files. 
#   Pipeline coherence, Supabase makes it easier to inspect and debug. 

#Then add your own reflection: what does this suggest about how you should evaluate a cloud tool when starting a new project?
#   This suggests it's important to make sure certain things are me by the cloud tool before using it. It's important a cloud tool is easy to acces, has good dataset transferability 
#   and that it can make the code easy to inspect and debug. 

# --- Cloud Landscape Question 3 --- # 
#For each of the four scenarios below, identify which service category from the taxonomy table applies (e.g., "object storage", "managed relational DB", "LLM API", "serverless compute") and name one specific provider or product that offers it.

#You need to store 10 TB of image files and retrieve them by filename from any machine.
    - Service: Object Storage. Example provider: AMAZON S3  
#You need to run an ML training job on a GPU for four hours, then shut it down.
    - Service Category: Compute (cloud compute) Example provider: AWS EC2 GPU instance.  
#You need to host a web API that automatically scales up when traffic spikes and scales down when it quiets.
    - Service Category: Serverless Compute  Example provider: AWS Lambda
#You need to send structured data to a large language model and get a text response back.
    - Service Category: LLM API  Example provider: OpenAI API 

# --- Cloud Landscape Question 4 --- # 
#The lesson says most projects don't use one provider for everything. Describe a simple data project of your own design 
# (one or two sentences is fine) and sketch a plausible stack using services from at least two different providers or products from the taxonomy table. 
#   A book recommendation dashboard that can collect ratings of popular books based on the genres and tropes. The data collected can be stored in a cloud database and it's 
# recommendations can be shown on a web app. Some plausible multi-provider stack can be Github for source code management and AWS S3 to store the raw dataset of the ratings. 

# Then answer: is there a benefit to consolidating to one provider, and what would you give up if you did?
#   Sticking to only one provider will make billing, management and security simplier. But doing this will mean giving up better services that other providers could offer. 
#   Just using one provider reduces flexibility. 