# 成功的方法

```sh
cd src
docker build -t xssplatform .
cd ..
problem_build
```

# 失败的方法

在主机中执行:

```sh
docker build -t learn_xssplatform .
docker run --runtime=sysbox-runc -it --rm learn_xssplatform
docker exec -it xxx /bin/sh
```

进入容器后再执行:

```sh
cd /app
docker compose up # 等待服务启动好
# 然后ctrl+c关闭服务，这时容器镜像和数据库都已经初始化好
touch prepared # 标记容器镜像已经初始化好
```

回到主机中再执行：

```
docker commit xxx learn_xssplatform_sysbox_runc
```

以上步骤失败了，启动时报错: exec format error /entrypoint.sh
