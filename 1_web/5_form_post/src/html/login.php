<?php

$usernameVar = 'USERNAME';
$passwdVar = 'PASSWD';
if ($_POST[$usernameVar] === 'test' && $_POST[$passwdVar] === '123456') {
    system('cat /flag'); // 执行cat命令显示文件/flag的内容
} else {
    echo "用户名或密码错误！";
}
?>
