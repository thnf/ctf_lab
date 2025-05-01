randomStr="TODO"
genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid  | md5sum |cut -c 1-$1)
}
genRandomStr 20 
secretKey="secret_key_$randomStr"
sed -i "s/secret_key_TODO/$secretKey/" /home/python/app/main.py
echo $GZCTF_FLAG > /flag
export GZCTF_FLAG=not_flag
GZCTF_FLAG=not_flag