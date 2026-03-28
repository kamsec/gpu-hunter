

read -s -p "Enter user password: " server_password && echo ''
ssh -i ssh-key user@some.server -p someport 'mkdir -p /etc/ssl/gpu-hunter'
scp -i ssh-key -P someport origin_cert.pem user@some.server:/tmp/
scp -i ssh-key -P someport priv_key.pem user@some.server:/tmp/

ssh -i ssh-key user@some.server -p someport "echo $server_password | sudo -S mv /tmp/origin_cert.pem /etc/ssl/gpu-hunter"
ssh -i ssh-key user@some.server -p someport "echo $server_password | sudo -S mv /tmp/priv_key.pem /etc/ssl/gpu-hunter"
