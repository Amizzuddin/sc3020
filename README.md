# SC3020 - Database System Principles (Project 1)

This project is done by the following students:

| S/No. | Name |
|:-----------|:-----------:|
|1         | Jia Ze       |
|2         | Keong Wee Kiat Edwin |
|3         | Krishnadas Manoj |
|4         | Mai Xiwen |
|5         | Ng Gim long |
|6         | Amizzuddin Amin Chan |

- [SC3020 - Database System Principles (Project 1)](#sc3020---database-system-principles-project-1)
- [Development](#development)
  - [Setup Guide](#setup-guide)
    - [Prerequisites](#prerequisites)
    - [Getting things running](#getting-things-running)
    - [Other Notes](#other-notes)
  - [Execute External Reference Project](#execute-external-reference-project)
    - [Sample Project 1](#sample-project-1)
    - [Sample Project 2](#sample-project-2)
- [Projects submission info](#projects-submission-info)
  - [Project 1](#project-1)
    - [Links](#links)
    - [Demo](#demo)
  - [Project 2](#project-2)

# Development

## Setup Guide
There are multiple ways to setup workspace, however only devcontainer setup will be mentioned as to ensure everyone is working on the similar environment

### Prerequisites

Making assumption that you will be working on Windows OS, You are required to download the following tools to get started

1. [Visual Studio Code](https://code.visualstudio.com/download): IDE that supports devcontainer
2. [Docker](https://www.docker.com/products/docker-desktop/): Development will be done in devcontainer. The reason for this approach is to synchronize all users to use the same tools and environment.
3. [WSL2](https://learn.microsoft.com/en-us/windows/wsl/install): For convenience, I strongly recommend that you have WSL2 installed on your windows machine as I am running the same setup as well. This way I can support if you have difficulties in getting things setup. More importantly, this will reduce the time needed to setup MS SQL database, GIT related actions and etc.

**NOTE**: If you are working on Linux or MAC, you will not need WSL2 setup

### Getting things running

Once you have the steps [above](#prerequisites), you will need to do the following:

1. [Setup Github SSH keys](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent): This is needed for easier git actions such as commit, push and PR
2. Launch docker on your machine. You dont have to do anything else, Just make sure docker is running cause this step is required to run docker containers on WSL2
3. Start WSL2, this should  take you to `/home` directory of the Ubuntu terminal (WSL2 only support Ubuntu distros) Clone this repository and input the following command
4. Run the command below:
   ```
   git clone git@github.com:Amizzuddin/sc3020.git
   ```
   This should create a folder named `sc2006_prject` on your `/home` directory
5. Now change your directory to the root of the repository by using the following command:

   ```
   cd ~/sc3020
   ```
6. Ensure you are at the right directory, you can execute the following command:

   ```
   pwd
   ```

   you should have something like `/home/<username>/sc3020` unless you place the repository some other directory this will be different from the provided example
7. Next, pull the image, Run the following command:

   ```
   ./run pull dev
   ```
8. Once build image is successful, when you run the following command:

   ```
   docker images 
   ```

   you should have the following printout:

   ```
    REPOSITORY                               TAG       IMAGE ID       CREATED             SIZE
    amizzuddin/sc3020_dev                    0.0.2     3fb35719278e   14 minutes ago      380MB
    sc3020_dev                               0.0.2     7275d66226dc   22 minutes ago      326MB
    devcontainer_template_dev                0.0.1     cdf9efd90128   About an hour ago   143MB
   ```

   **NOTE**: Running this script will build both Development and Production image. I understand it is not a smart way to build both image when Production is not ready but let it be this way for now.
   REMARKS: If you have issue and not sure how to go about, DO NOT HESITATE to contact me. Please do it over teams because I can  see your screen.

9. Run VSCode by the following command:

   ```
   code .
   ```

11. Now proceed to run the VScode in devcontainer mode. Refer the below image for more guide:  
   ![Devcontainer Guide](/media/DevcontainerGuide.gif)

12. You should be good for development now

### Other Notes
If you have any problems with github, Dont hesistate to contact me. make a habbit to do small commit and push cause this will keep a record of your changes on server which is safer than placing them on your local machine. Once your code lost there is no way to retrieve it if you leave it on local machine

## Execute External Reference Project
Execution of External reference project is **ONLY** available in `devcontainer` mode. The reason for this is to prevent sample code "leak" to actual demo code meant for submission. This idea of having the sample project into the devcontainer to provide a benchmark. 

### Sample Project 1
![Sample Project 1 Guide](/media/ExternalSampleProject1.gif)

### Sample Project 2
![Sample Project 2 Guide](/media/ExternalSampleProject2.gif)

# Projects submission info
All Demo will be based using `docker desktop` apllication. Although you still can launch using using command line on `powershell` and `wsl2`. This provided you are familiar with command line. 

## Project 1

### Links
- Report
  - [True copy](https://entuedu-my.sharepoint.com/:w:/r/personal/wkeong001_e_ntu_edu_sg/Documents/SC3020%20-%20Database%20System%20Principles/SC3020_Database%20System%20Principles%20_Assignment%201%20Report_Group%202.docx?d=w53edf00976eb4eb29cf379a13689b378&csf=1&web=1&e=tY0fAM)
  - [PDF copy](/assignments/project1/SC3020_Database%20System%20Principles%20_Assignment%201%20Report_Group%202.pdf)
- User Guide
  - [True copy](https://entuedu-my.sharepoint.com/:w:/r/personal/wkeong001_e_ntu_edu_sg/Documents/SC3020%20-%20Database%20System%20Principles/SC3020_Project%201_UserGuide_Group%202.docx?d=wbb8f77dc514d412c99ea9f4d3db73a0c&csf=1&web=1&e=ceeoO9)
  - [PDF copy](/assignments/project1/SC3020_Project%201_UserGuide_Group%202.pdf)
- Presentation slides
  - [True copy](https://www.canva.com/design/DAGe9bOFWbA/EtOJdGF34b-pVbzC86MO7A/edit?utm_content=DAGe9bOFWbA&utm_campaign=designshare&utm_medium=link2&utm_source=sharebutton)
  - [PDF copy](/assignments/project1/SC3020%20Project%201%20Presentation.pdf)

### Demo
![Demo Project 1 Guide](/media/Project1Demo.gif)

## Project 2
To be update