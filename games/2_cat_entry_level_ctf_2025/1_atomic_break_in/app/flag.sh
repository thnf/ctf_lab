randomStr="TODO"
genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid  | md5sum |cut -c 1-$1)
}
genRandomStr 20 
secretKey="secret_key_$randomStr"
genRandomStr 20
password="passwd_$randomStr"
sed -i "s/FLAG_TODO/$GZCTF_FLAG/" /home/python/app/main.py
sed -i "s/PASSWORD_TODO/$password/" /home/python/app/main.py
sed -i "s/secret_key_TODO/$secretKey/" /home/python/app/main.py
sed -i "s/secret_key_TODO/$secretKey/" /home/python/app/templates/index.html
export GZCTF_FLAG=not_flag
GZCTF_FLAG=not_flag