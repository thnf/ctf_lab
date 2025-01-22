<?php

$usernameVar = 'USERNAME';
$passwdVar = 'PASSWD';
if ($_GET[$usernameVar] === 'test' && $_GET[$passwdVar] === '123456') {
    system('cat /flag'); // 执行cat命令显示文件/flag的内容
} else {
    echo "用户名或密码错误！";
}
?>
