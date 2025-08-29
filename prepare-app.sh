#!/bin/bash
echo "Preparing app..."
docker network create contact_net
docker volume create contact_db_data
docker-compose build

