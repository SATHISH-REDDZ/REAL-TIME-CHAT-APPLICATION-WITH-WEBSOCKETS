# 🚀 Real-Time Chat Application with WebSockets

A full-stack, enterprise-style **Real-Time Chat Application** built with **Python, Flask, WebSockets, SQLite, HTML, CSS, and JavaScript**. The application provides secure authentication, real-time communication, private and public chat rooms, direct messaging, user profiles, presence management, notifications, and administrative functionality.

The project is designed to demonstrate how modern real-time communication systems can be developed using a Python-based backend and WebSocket technology while maintaining a clean, modular, scalable, and maintainable project architecture.

---
📌 Project Information

Property	Value

Project Type	Full-Stack Web Application

Project Domain	Real-Time Communication / Web Application

Project Name	Real-Time Chat Application with WebSockets

Programming Language	Python 3.11

Backend Framework	Flask

Real-Time Technology	WebSockets

Database	SQLite

Frontend	HTML5, CSS3, JavaScript

Authentication	User Registration, Login, Logout, Password Reset & Password Change

Messaging	Real-Time Chat & Direct Messaging

Chat Rooms	Public & Private Rooms

Authorization	Room Membership & Access Control

User Management	User Profiles & Administrative Management

Presence System	Online, Away, DND & Offline

Notifications	Real-Time Notifications

Data Management	SQLite Database & Database Scripts

Testing Framework	pytest

Containerization	Docker & Docker Compose

Development Environment	Visual Studio Code / Antigravity

Version Control	Git & GitHub

Operating System	Windows / Linux / macOS

Project Status	✅ Completed

License	MIT License

Technology	Purpose

Python	Core backend programming

Flask	Web application backend

WebSockets	Real-time bidirectional communication

SQLite	Relational database

HTML5	Web page structure

CSS3	User interface styling

JavaScript	Frontend functionality and WebSocket handling

pytest	Automated testing

Docker	Application containerization

Docker Compose	Container configuration

Git	Version control

GitHub	Source-code hosting

Visual Studio Code / Antigravity	Development environment

---

🔗 Official Technology Links

🐍 Python: https://docs.python.org/3/

🌐 Flask: https://flask.palletsprojects.com/

⚡ WebSockets: https://developer.mozilla.org/en-US/docs/Web/API/WebSocket

🗄️ SQLite: https://www.sqlite.org/docs.html

🟨 JavaScript: https://developer.mozilla.org/en-US/docs/Web/JavaScript

🧱 HTML5: https://developer.mozilla.org/en-US/docs/Web/HTML

🎨 CSS3: https://developer.mozilla.org/en-US/docs/Web/CSS

🧪 pytest: https://docs.pytest.org/

🐳 Docker: https://docs.docker.com/

🔧 Git: https://git-scm.com/doc

🐙 GitHub: https://docs.github.com/

💻 Visual Studio Code: https://code.visualstudio.com/docs

---
📌 Project Overview

The Real-Time Chat Application with WebSockets is a full-stack web application designed to provide fast and interactive communication between users.

Unlike traditional request-response communication, the application uses WebSocket technology to maintain a persistent connection between the client and server. This allows messages, notifications, and presence updates to be delivered in real time without continuously refreshing the browser.
---

🚀 Major Features

🔐 User Registration & Authentication

🔑 Login & Logout

🔄 Password Reset

🔒 Password Change

👤 User Profiles

🟢 Online Presence

🟡 Away Status

🔴 Do Not Disturb Status

⚫ Offline Status

💬 Real-Time Messaging

✉️ Direct/Private Messaging

🏠 Public Chat Rooms

🔐 Private Chat Rooms

👥 Room Membership Management

🛡️ Authorization & Access Control

🔔 Real-Time Notifications

👨‍💼 Admin Dashboard

👥 User Management

🗄️ SQLite Database

🧪 Automated Testing

🐳 Docker Support

📚 WebSocket Documentation

🔧 Database Initialization & Seeding

💾 Database Backup
---
## 🛠️ Tools & Technologies Used

---
- [Python](https://docs.python.org/3/) – Backend programming

- [Flask](https://flask.palletsprojects.com/) – Web application framework

- [WebSockets](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket) – Real-time communication

- [SQLite](https://www.sqlite.org/docs.html) – Database management

- [HTML5](https://developer.mozilla.org/en-US/docs/Web/HTML) – Frontend structure

- [CSS3](https://developer.mozilla.org/en-US/docs/Web/CSS) – UI styling

- [JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript) – Frontend functionality and WebSocket handling

- [Docker](https://docs.docker.com/) – Containerization

- [Docker Compose](https://docs.docker.com/compose/) – Container orchestration

- [Git](https://git-scm.com/doc) – Version control

- [GitHub](https://docs.github.com/) – Source-code hosting

- [Visual Studio Code](https://code.visualstudio.com/docs) – Development environment

- [pytest](https://docs.pytest.org/) – Automated testing
---

## 📌 Project Overview

The **Real-Time Chat Application with WebSockets** is a web-based communication platform that allows registered users to communicate instantly without continuously refreshing the browser.

Traditional web applications normally use HTTP requests where the browser sends a request to the server and waits for a response. This approach is not ideal for real-time communication because new messages, notifications, and presence updates may require repeated requests.

This project solves that problem by implementing **WebSocket-based real-time communication**. A persistent connection is established between the client and server so that messages and events can be delivered immediately.

The application provides multiple communication modes:

* 👤 User-to-user direct messaging
* 💬 Real-time chat
* 🏠 Public chat rooms
* 🔐 Private chat rooms
* 👥 Room membership management
* 🟢 Online/offline presence
* 🟡 Away status
* 🔴 Do Not Disturb status
* 🔔 Real-time notifications
* 👤 User profiles
* 🔑 Secure authentication
* 🔄 Password reset
* 🔒 Password change
* 🛡️ Authorization and access control
* 👨‍💼 Administrative dashboard
* 📊 User management
* 🧪 Automated testing
* 🐳 Docker support

The application is structured to separate frontend, backend, database, WebSocket communication, configuration, scripts, tests, and documentation.

---

# 🎯 Objectives

The primary objectives of this project are:

1. Build a complete real-time communication platform.
2. Implement WebSocket communication using a Python Flask backend.
3. Provide secure user registration and authentication.
4. Support public and private communication.
5. Implement direct/private messaging between users.
6. Implement real-time user presence.
7. Provide room-based communication.
8. Implement authorization for private rooms.
9. Provide user profile management.
10. Implement password recovery and password management.
11. Provide real-time notifications.
12. Create a responsive web interface.
13. Maintain a modular and maintainable codebase.
14. Add automated tests for major application components.
15. Support containerized deployment using Docker.

---

# ✨ Key Features

## 🔐 1. Authentication and Authorization

The application provides a complete authentication workflow.

Users can:

* Register a new account
* Log in securely
* Log out
* Change their password
* Request password recovery
* Reset their password
* Access authenticated pages
* Maintain authenticated sessions

Authentication ensures that protected resources are accessible only to authorized users.

The application also separates authentication from authorization. Authentication verifies **who the user is**, while authorization determines **what the user is allowed to access**.

Examples include:

* Accessing private rooms
* Sending messages
* Managing memberships
* Accessing administrative functionality

---

## 👤 2. User Profiles

Each user can maintain a profile containing information such as:

* Username
* Profile information
* Bio
* Account details
* Presence/status information

The profile interface allows users to view and manage their personal information.

The project includes dedicated frontend resources such as:

```text
templates/profile.html
static/css/profile.css
static/js/profile.js
```

This separation makes profile functionality easier to maintain and extend.

---

## 🟢 3. Presence Management

Real-time applications require an effective way to determine whether users are available.

This application supports multiple presence states:

* 🟢 Online
* 🟡 Away
* 🔴 Do Not Disturb
* ⚫ Offline

Presence information can be used throughout the application to improve the communication experience.

For example, users can identify whether another user is currently available before starting a conversation.

---

# 💬 4. Real-Time WebSocket Messaging

The main feature of the project is **real-time communication using WebSockets**.

Once the client establishes a WebSocket connection with the server, communication can occur without repeatedly creating standard HTTP requests.

The general communication flow is:

```text
User A
   │
   │ Sends message
   ▼
Frontend JavaScript
   │
   │ WebSocket event
   ▼
Flask Backend
   │
   │ Validate / authorize
   ▼
Message Processing
   │
   ├──────────────► Database
   │
   └──────────────► WebSocket Event
                         │
                         ▼
                    User B
```

When a user sends a message:

1. The frontend captures the message.
2. JavaScript sends the event through the WebSocket connection.
3. The Flask backend receives the event.
4. The server validates the request.
5. Authorization rules are applied.
6. The message can be persisted in the database.
7. The server broadcasts or delivers the event to the appropriate recipient or room.
8. The receiving client updates the chat interface immediately.

This eliminates the need for constant page refreshes.

---

# 🏠 5. Public and Private Rooms

The application supports room-based communication.

### Public Rooms

Public rooms can be used for general communication where eligible users can participate.

Examples:

```text
General
Technology
Projects
Announcements
```

### Private Rooms

Private rooms restrict access to authorized members.

Private rooms are useful for:

* Teams
* Projects
* Private discussions
* Administrative communication
* Restricted groups

Membership authorization ensures that unauthorized users cannot simply access a private room.

---

# 👥 6. Room Membership and Authorization

Room membership is an important security feature.

The system can determine whether a user has permission to access a particular room before allowing communication.

A typical authorization flow is:

```text
User requests room
        │
        ▼
Is user authenticated?
        │
     ┌──┴──┐
     │     │
    NO    YES
     │     │
 Reject    ▼
        Is room public?
          │
       ┌──┴──┐
      YES    NO
       │      │
     Allow    ▼
          Is user a member?
             │
          ┌──┴──┐
         YES    NO
          │      │
        Allow   Reject
```

This prevents unauthorized access to private conversations.

---

# ✉️ 7. Direct / Private Messaging

Users can communicate directly with other users through private conversations.

Direct messaging provides:

* One-to-one conversations
* Real-time message delivery
* Private communication
* Message persistence
* Conversation management

This feature demonstrates how WebSockets can be used for both room-based communication and user-specific communication.

---

# 🔔 8. Real-Time Notifications

The project contains a notification system for delivering important events to users.

Notifications can be used for events such as:

* New messages
* Room-related events
* User interactions
* Application updates
* Administrative events

Frontend notification functionality is organized separately:

```text
static/js/notifications.js
```

This allows the notification system to be extended independently from the main chat interface.

---

# 👨‍💼 9. Administrative Dashboard

The application includes administrative functionality for managing users and application resources.

Important frontend files include:

```text
templates/admin/dashboard.html
templates/admin/users.html
static/css/admin.css
```

Administrative functionality can be used to:

* View users
* Manage users
* Monitor application information
* Access administrative operations

Administrative resources are separated from normal user-facing resources to improve organization and access control.

---

# 🛡️ Security

Security is an important part of the application architecture.

The project includes security considerations such as:

### Authentication

Only authenticated users should be allowed to access protected functionality.

### Authorization

Users must have appropriate permissions before accessing restricted rooms or administrative resources.

### Password Management

Password-related workflows include:

* Password change
* Forgot password
* Password reset

### Session Protection

Authentication state is maintained through the backend authentication system.

### Input Validation

User input should be validated before processing or storing it.

### Private Room Protection

Private rooms require appropriate membership authorization.

### Environment Configuration

Sensitive configuration values should be stored using environment variables rather than hard-coded directly into source code.

The repository contains:

```text
.env.example
```

which can be used as a template for local environment configuration.

---

# 🧩 Technology Stack

## Backend

* **Python**
* **Flask**
* WebSocket communication
* SQLite
* Python-based configuration and backend modules

## Frontend

* HTML5
* CSS3
* JavaScript

## Database

* SQLite
* Database initialization scripts
* Database backup functionality
* Seed data functionality

## Testing

* Python testing framework
* Automated application tests

## DevOps / Deployment

* Docker
* Docker Compose
* Requirements management
* Environment configuration

## Development Tools

* Visual Studio Code / Antigravity
* Git
* GitHub
* PowerShell / Terminal

---

# 📁 Project Structure

The project follows a modular structure:

```text
REAL-TIME-CHAT-APPLICATION-WITH-WEBSOCKETS/
│
├── .env.example
├── .github/
├── .gitignore
├── Dockerfile
├── README.md
├── app.py
├── config.py
├── docker-compose.yml
├── requirements.txt
├── run.py
│
├── app/
│   ├── ...
│
├── database/
│   ├── ...
│
├── docs/
│   ├── websocket.md
│   └── websocket-events.md
│
├── scripts/
│   ├── backup_db.py
│   ├── init_db.py
│   └── seed_db.py
│
├── static/
│   ├── css/
│   │   ├── admin.css
│   │   ├── auth.css
│   │   ├── chat.css
│   │   ├── profile.css
│   │   └── style.css
│   │
│   └── js/
│       ├── auth.js
│       ├── chat.js
│       ├── main.js
│       ├── notifications.js
│       ├── profile.js
│       ├── rooms.js
│       └── websocket.js
│
├── templates/
│   ├── admin/
│   │   ├── dashboard.html
│   │   └── users.html
│   ├── base.html
│   ├── chat.html
│   ├── dashboard.html
│   ├── error.html
│   ├── forgot_password.html
│   ├── index.html
│   ├── login.html
│   ├── profile.html
│   ├── register.html
│   ├── reset_password.html
│   └── rooms.html
│
└── tests/
    ├── __init__.py
    ├── conftest.py
    ├── test_auth.py
    ├── test_chat.py
    ├── test_messages.py
    ├── test_rooms.py
    ├── test_users.py
    └── test_websocket.py
```

---

# 🗄️ Database Layer

SQLite is used as the database for the application.

The database layer is responsible for storing application data such as:

* Users
* Authentication-related information
* User profiles
* Rooms
* Room memberships
* Messages
* Conversations
* Notifications
* Other application records

Database-related utilities are maintained separately under:

```text
database/
```

and:

```text
scripts/
```

The project includes database utility scripts such as:

```text
scripts/init_db.py
scripts/seed_db.py
scripts/backup_db.py
```

### Database Initialization

`init_db.py` can be used to initialize the application's database structure.

### Database Seeding

`seed_db.py` can be used to populate the database with initial or demonstration data.

### Database Backup

`backup_db.py` provides functionality for creating database backups.

Separating these operations into dedicated scripts makes database management easier during development and deployment.

---

# 🖥️ Frontend Architecture

The frontend is built using:

* HTML
* CSS
* JavaScript

The templates are organized according to application functionality.

Examples:

```text
login.html
register.html
chat.html
rooms.html
profile.html
dashboard.html
```

The CSS files are separated by feature:

```text
auth.css
chat.css
profile.css
admin.css
style.css
```

JavaScript functionality is similarly modularized:

```text
auth.js
chat.js
rooms.js
profile.js
notifications.js
websocket.js
main.js
```

This architecture avoids placing the entire application's frontend logic into one large JavaScript file.

---

# ⚡ WebSocket Architecture

The WebSocket layer is one of the most important parts of the project.

The client-side WebSocket functionality is maintained in:

```text
static/js/websocket.js
```

Chat-specific functionality is maintained in:

```text
static/js/chat.js
```

WebSocket documentation is maintained in:

```text
docs/websocket.md
docs/websocket-events.md
```

The separation between WebSocket communication and UI logic makes the application easier to maintain.

A typical event lifecycle is:

```text
Connect
   ↓
Authenticate / Identify User
   ↓
Join Room or Conversation
   ↓
Send / Receive Events
   ↓
Process Message
   ↓
Persist Data
   ↓
Broadcast / Deliver Event
   ↓
Update UI
```

This architecture can later be extended with additional real-time events such as typing indicators, read receipts, message reactions, and live activity updates.

---

# 🧪 Testing

The project includes a dedicated `tests/` directory.

Testing files include:

```text
tests/test_auth.py
tests/test_chat.py
tests/test_messages.py
tests/test_rooms.py
tests/test_users.py
tests/test_websocket.py
tests/conftest.py
```

The tests are organized according to application functionality.

Testing areas include:

* Authentication
* Chat functionality
* Messages
* Rooms
* Users
* WebSocket functionality

This provides a foundation for validating application behavior and reducing regressions when new features are introduced.

---

# 🐳 Docker Support

The project includes Docker configuration:

```text
Dockerfile
docker-compose.yml
```

Docker allows the application environment to be packaged consistently.

Instead of manually configuring every dependency on a new system, the application can be built inside a container using the project's configuration.

Docker Compose can also simplify multi-service development if additional services are introduced in the future.

---

# ⚙️ Installation and Setup

## 1. Clone the Repository

```bash
git clone https://github.com/SATHISH-REDDZ/REAL-TIME-CHAT-APPLICATION-WITH-WEBSOCKETS.git
```

Move into the project directory:

```bash
cd REAL-TIME-CHAT-APPLICATION-WITH-WEBSOCKETS
```

## 2. Create a Virtual Environment

Windows:

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## 4. Configure Environment Variables

Create a `.env` file based on:

```text
.env.example
```

Add the required application configuration values.

Do not commit sensitive credentials or secret keys to GitHub.

## 5. Initialize the Database

Use the database initialization script:

```bash
python scripts/init_db.py
```

If seed data is required:

```bash
python scripts/seed_db.py
```

## 6. Run the Application

The application can be started using the project's Python entry point, for example:

```bash
python run.py
```

The exact startup configuration can be adjusted according to the environment and deployment setup.

---

# 🔄 Application Workflow

A typical user workflow is:

```text
Open Application
       ↓
Register / Login
       ↓
Authentication
       ↓
Dashboard
       ↓
View Profile / Rooms / Conversations
       ↓
Join a Room or Start Direct Message
       ↓
WebSocket Connection
       ↓
Send and Receive Messages
       ↓
Real-Time Notifications
       ↓
Logout
```

For a private room:

```text
Login
  ↓
Select Private Room
  ↓
Membership Verification
  ↓
Authorized?
  ├── No → Access Denied
  │
  └── Yes
       ↓
   Join Room
       ↓
Real-Time Communication
```

---

# 📚 Documentation

The project includes dedicated WebSocket documentation:

```text
docs/websocket.md
docs/websocket-events.md
```

These documents provide a centralized location for documenting the real-time communication architecture and WebSocket events.

Documentation is important because WebSocket systems can contain multiple event types and communication flows that should be clearly defined for future maintenance.

---

# 📈 Advantages of the Project

This project demonstrates several practical software engineering concepts.

### Real-Time Communication

Messages can be delivered without continuously refreshing the page.

### Modular Architecture

Frontend, backend, database, testing, scripts, and documentation are separated.

### Authentication

The system provides a complete user authentication workflow.

### Authorization

Restricted functionality can be protected based on user permissions and room membership.

### Scalable Foundation

The modular architecture makes it easier to introduce additional services and functionality.

### Testing

Dedicated tests provide a foundation for validating important application components.

### Dockerization

Docker support makes the application easier to package and deploy consistently.

---

# 🔮 Future Enhancements

The project can be extended with additional features such as:

* 📎 File and image sharing
* 🎤 Voice messages
* 📹 Video calling
* 😀 Emoji reactions
* ✍️ Typing indicators
* ✓ Message read receipts
* 🗑️ Message deletion
* ✏️ Message editing
* 🔎 Advanced message search
* 📌 Pinned messages
* 🔔 Custom notification preferences
* 🌙 Advanced theme support
* 📱 Progressive Web App support
* 🔐 Two-factor authentication
* 🚀 Redis-based WebSocket scaling
* 📊 Advanced analytics
* ☁️ Cloud deployment
* 🧱 PostgreSQL production database
* ⚙️ CI/CD automation
* 📈 Application monitoring

These enhancements can transform the project from a development-focused application into a highly scalable production communication platform.

---

# 🧠 Skills Demonstrated

This project demonstrates practical knowledge of:

* Python programming
* Flask web development
* WebSocket communication
* Real-time application development
* HTML
* CSS
* JavaScript
* REST-style backend development
* Authentication
* Authorization
* Session management
* Database management
* SQLite
* CRUD operations
* Room management
* User management
* Private messaging
* Event-driven programming
* Frontend/backend integration
* Automated testing
* Git
* GitHub
* Docker
* Docker Compose
* Environment configuration
* Software architecture
* Project documentation

---

# 🏆 Project Highlights

⭐ Full-stack real-time communication platform

⭐ WebSocket-based instant messaging

⭐ Public and private rooms

⭐ Direct/private messaging

⭐ User authentication and authorization

⭐ Password reset and password change

⭐ User profiles and presence management

⭐ Online, Away, DND, and Offline status

⭐ Real-time notifications

⭐ Administrative dashboard

⭐ SQLite database integration

⭐ Automated testing structure

⭐ Docker and Docker Compose support

⭐ Modular frontend architecture

⭐ Dedicated WebSocket documentation

⭐ GitHub-ready professional project structure

---

# 📌 Conclusion

The **Real-Time Chat Application with WebSockets** is a complete full-stack project demonstrating how real-time communication can be implemented using a Python Flask backend, WebSocket technology, SQLite database, and a modular HTML/CSS/JavaScript frontend.

The application goes beyond basic messaging by implementing authentication, authorization, profiles, presence states, public and private rooms, direct messaging, notifications, administrative functionality, database utilities, automated tests, Docker support, and WebSocket documentation.

The project provides a strong foundation for understanding **real-time web application architecture, event-driven communication, backend development, frontend integration, database management, security, testing, and deployment**.

It can also be extended into a production-grade communication platform by introducing technologies such as PostgreSQL, Redis, cloud infrastructure, CI/CD pipelines, centralized logging, monitoring, horizontal WebSocket scaling, and advanced communication features.

---
