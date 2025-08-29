#!/bin/bash
echo "Removing app..."
docker-compose down -v --rmi all
docker network rm contact_net
docker volume rm contact_db_data

