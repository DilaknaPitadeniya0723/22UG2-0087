# Contact Book App

## Overview

The Contact Book App is a simple web application that allows users to store, view, and manage their contacts easily. Built with a Python Flask backend and an Nginx frontend, this app provides a lightweight and efficient solution for keeping track of personal or professional contacts.

## Deployment Requirements

To run this application, you will need:

* Docker
* Docker Compose

## Application Structure

The app runs using three main components:

* **Database:** MySQL 8.0, storing all contact information (port 3306).
* **Backend:** Python Flask API that handles all requests and logic (port 5000).
* **Frontend:** Nginx web server that serves the user interface (port 8080).

## Network and Storage

* **Docker Network:** `contact_net`
* **Persistent Storage:** `db_data` volume for MySQL data

## How to Use

```bash
# Prepare the application environment
./prepare-app.sh

# Start the application
./start-app.sh

# Stop the application
./stop-app.sh

# Remove the application and containers
./remove-app.sh