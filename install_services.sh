#!/bin/bash
echo "Setting up car to start automatically on boot"
echo "============================================="

# Create service file
SERVICE_FILE="/etc/systemd/system/bt_car.service"

sudo tee $SERVICE_FILE > /dev/null <<EOF
[Unit]
Description=Bluetooth Car Controller
After=bluetooth.target
Wants=bluetooth.target

[Service]
Type=simple
User=pi
ExecStart=/usr/bin/python3 /home/pi/bt_car.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# Reload systemd and enable service
sudo systemctl daemon-reload
sudo systemctl enable bt_car.service

echo ""
echo "Service installed!"
echo "The car will start automatically on boot"
echo ""
echo "Commands to control the service:"
echo "  sudo systemctl start bt_car   # Start now"
echo "  sudo systemctl stop bt_car    # Stop"
echo "  sudo systemctl status bt_car  # Check status"
echo "  journalctl -u bt_car -f       # View logs"