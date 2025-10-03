# Flask Foreground Deployment Guide

This repository demonstrates how to run a simple Flask application in the **foreground** on an AWS EC2 instance.  
Running in the foreground is recommended for **development and debugging** since all logs and errors are directly visible in the terminal.  

---

## Prerequisites
- An AWS EC2 instance (Amazon Linux 2 or Ubuntu)
- Python 3.x installed
- Proper **Security Group** rule allowing inbound traffic on the application port (default: `5000`)
- Terminal/SSH access to the EC2 instance

---

## How to Run

1. **Update the system packages**  
   Ensure your EC2 instance is up to date before setting up Python and dependencies.

2. **Create and activate a Python virtual environment**  
   Use `venv` to isolate dependencies for your Flask application.

3. **Install project dependencies**  
   Install the required packages (listed in `requirements.txt`) inside your virtual environment.

4. **Start the Flask application**  
   Run the Flask app with Python.  
   The application will:
   - Start in the **foreground**
   - Display logs and errors in real time
   - Stop when you press `CTRL + C`

5. **Test the application**  
   - From the EC2 instance: `curl http://127.0.0.1:5000/`  
   - From your local machine: open `http://<EC2_PUBLIC_IP>:5000/` in your browser (ensure the port is allowed in the Security Group).

---

## Notes
- Foreground mode is suitable for **development and testing**.  
- For production deployment, consider using a process manager such as **Gunicorn with systemd**, Docker, or AWS ECS/EKS for better stability and scalability.  
- Logs will be visible directly in the terminal session while the application is running.

---
