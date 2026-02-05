#!/bin/bash
echo "Setting up Raspberry Pi Car Project"
echo "==================================="

# Update system
echo "Updating system packages..."
sudo apt-get update
sudo apt-get upgrade -y

# Install required Python libraries
echo "Installing Python libraries..."
sudo pip3 install buildhat
sudo pip3 install bluedot

# Enable required interfaces
echo "Configuring interfaces..."
sudo raspi-config nonint do_serial 2  # Enable serial port, disable console

echo ""
echo "Setup complete!"
echo "Please reboot your Raspberry Pi"
echo "sudo reboot"