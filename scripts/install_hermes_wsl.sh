#!/bin/bash
# Official Non-Interactive Hermes Agent Installer for WSL2 / Linux
set -e

export PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:$PATH

echo "Installing Hermes Agent framework..."
rm -rf ~/hermes-lab
curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh > /tmp/hermes_install.sh

# Remove the /dev/tty read that blocks non-interactive installs in WSL
sed -i 's/read -r answer < \/dev\/tty/answer="n"/g' /tmp/hermes_install.sh
# Remove --with-deps to avoid playwright sudo prompts
sed -i 's/--with-deps//g' /tmp/hermes_install.sh

bash /tmp/hermes_install.sh --dir ~/hermes-lab --skip-setup

echo "Hermes Agent framework successfully installed in ~/hermes-lab!"
