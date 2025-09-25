# vault

# install vault in linux
# 1. Download Vault
wget https://releases.hashicorp.com/vault/1.15.0/vault_1.15.0_linux_amd64.zip

# 2. Unzip
unzip vault_1.15.0_linux_amd64.zip

# 3. Move to /usr/local/bin
sudo mv vault /usr/local/bin/

# 4. Check version
vault version

# run vault in dev mode 
vault server -dev

